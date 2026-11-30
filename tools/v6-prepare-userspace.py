#!/usr/bin/env python3
"""Offline V6 userspace package builder. No ADB, flash or boot modifications.
Run from the V6 repo after the matching mesa-ios CI build. This prepares a
HERODRP1 blob; do not write it until a live backup and geometry check exist.
"""
import argparse, hashlib, importlib.util, json, os, pathlib, plistlib, re, shutil, struct, subprocess, tempfile, time

FW = {'semco': '4a9a07f69a0b56c9cacace2ac06705fa16c5973b3594005286afcb59b3610339',
      'murata': '3151f883c2ccc61d2da38c92ef0a266d42754f626ea0579c7c7138265c52bf77'}
LIBS = ('libOSMesa.8.dylib','libdrm.2.dylib','libheroeagl.dylib','libhakiosgl.dylib','libherosb.dylib','libheroapp.dylib','libnotefecam.dylib','libhakiosair.dylib','libhakiosmetal.dylib')

def require(condition, reason):
    if not condition: raise ValueError(reason)

def sha(data): return hashlib.sha256(data).hexdigest()

def manifest(artifact):
    result = {}
    for line in (artifact/'SHA256SUMS').read_text().splitlines():
        match = re.fullmatch(r'([a-f0-9]{64})\s+\*?(.+)', line)
        require(match, 'Invalid SHA256SUMS record')
        digest, name = match.groups()
        name = name.removeprefix('out/') if hasattr(str, 'removeprefix') else (name[4:] if name.startswith('out/') else name)
        p = pathlib.PurePosixPath(name)
        require(not p.is_absolute() and '..' not in p.parts and str(p)==name and name not in result, 'Unsafe or duplicate manifest path: '+name)
        f = artifact/name
        require(f.is_file() and not f.is_symlink() and f.resolve().is_relative_to(artifact), 'Missing/unsafe artifact member: '+name)
        require(sha(f.read_bytes())==digest, 'Checksum mismatch: '+name)
        result[name]=digest
    return result

def firmware(path, variant):
    data=path.read_bytes()
    require(sha(data)==FW[variant], 'Firmware hash does not match recovered '+variant+' image')
    i=0; last=None
    while i<len(data):
        require(len(data)-i>=3, 'Truncated HCD record')
        last, n=struct.unpack_from('<HB', data, i)
        i+=3+n
        require(i<=len(data), 'Truncated HCD payload')
    require(last==0xfc4e, 'Missing terminal HCD Launch_RAM')
    return data

def macho(data, name, kind):
    require(len(data)>=32, 'Short Mach-O: '+name)
    magic,cpu,sub,typ,ncmd,sz,_,_=struct.unpack_from('<8I', data)
    require(magic==0xfeedfacf and cpu==0x100000c and sub&0xffffff!=2 and typ==kind, 'Unexpected Mach-O target/type: '+name)
    require(32+sz<=len(data) and ncmd<=sz//8, 'Invalid Mach-O commands: '+name)
    p=32; target=False; signed=False; deps=[]
    for _ in range(ncmd):
        require(p+8<=32+sz, 'Truncated command: '+name)
        c,n=struct.unpack_from('<II',data,p)
        require(n>=8 and n%4==0 and p+n<=32+sz, 'Bad command size: '+name)
        if c==0x32:
            require(n>=24, 'Short build version: '+name)
            platform,minos=struct.unpack_from('<II',data,p+8)
            require(platform==2 and minos<=0x100710, 'Not iOS 16.7 compatible: '+name)
            target=True
        elif c==0x25:
            require(n>=16 and struct.unpack_from('<I',data,p+8)[0]<=0x100710, 'iOS deployment target too new: '+name)
            target=True
        elif c==0x1d:
            require(n>=16,'Short code signature: '+name)
            off,size=struct.unpack_from('<II',data,p+8)
            require(size>0 and off+size<=len(data),'Bad code signature range: '+name)
            signed=True
        elif c in (0xc,0x80000018,0x8000001f,0x20,0x80000023):
            require(n>=24,'Short dependency command: '+name)
            off=struct.unpack_from('<I',data,p+8)[0]
            require(24<=off<n,'Bad dependency name: '+name)
            raw=data[p+off:p+n]; require(b'\0' in raw,'Unterminated dependency: '+name)
            deps.append(raw.split(b'\0',1)[0].decode())
        p+=n
    require(p==32+sz and target and signed, 'No iOS target or signature: '+name)
    return deps

def build(args):
    repo=pathlib.Path(__file__).resolve().parent.parent
    artifact=args.artifact.resolve()
    revision=subprocess.check_output(['git','-C',str(repo),'rev-parse','HEAD'],text=True).strip()
    require(re.fullmatch('[0-9a-f]{40}',revision) and (artifact/'SOURCE_COMMIT').read_text().strip()==revision, 'Artifact SOURCE_COMMIT differs from local HEAD')
    require(not subprocess.check_output(['git','-C',str(repo),'status','--porcelain','--untracked-files=no'],text=True).strip(), 'Tracked source changes are not committed')
    checks=manifest(artifact)
    names=['hero-run','metal/HeroMetal','metal/Info.plist']+['lib/'+x for x in LIBS]
    if 'lib/libglapi.0.dylib' in checks: names.append('lib/libglapi.0.dylib')
    require(all(x in checks for x in names),'Required V6 artifact files missing: '+str(set(names)-checks.keys()))
    # Check the manifest, actual Mach-O target, signatures and local dependency closure.
    for name in names:
        p=artifact/name
        if name=='metal/Info.plist':
            info=plistlib.loads(p.read_bytes())
            require(info.get('CFBundleExecutable')=='HeroMetal' and info.get('NSPrincipalClass')=='HeroMetalDevice','Unexpected Metal plugin identity')
            continue
        kind=2 if name=='hero-run' else 8 if name=='metal/HeroMetal' else 6
        for dep in macho(p.read_bytes(),name,kind):
            if dep.startswith(('/System/Library/','/usr/lib/')): continue
            if dep.startswith(('@rpath/','@loader_path/','/private/var/herolte/lib/')):
                require('lib/'+dep.rsplit('/',1)[-1] in names, 'Missing packaged dependency: '+dep)
            else: raise ValueError('Unexpected dependency: '+dep)
        subprocess.run(['codesign','--verify','--strict',str(p)],check=True)
    if args.firmware: require(args.variant is not None,'Specify the confirmed module variant')
    if args.variant: require(args.firmware is not None,'Variant requires firmware file')
    bt=bool(args.firmware)
    fw=firmware(args.firmware,args.variant) if bt else None
    spec=importlib.util.spec_from_file_location('drop',repo/'tools/herolte-drop.py')
    drop=importlib.util.module_from_spec(spec); spec.loader.exec_module(drop)
    with tempfile.TemporaryDirectory() as tmp:
        root=pathlib.Path(tmp); items=[]
        def put(dest,data,mode):
            f=root/dest; f.parent.mkdir(parents=True,exist_ok=True); f.write_bytes(data); f.chmod(mode); items.append((dest,str(f)))
        for name in names:
            put('autorun' if name=='hero-run' else name,(artifact/('lib/libhakiosgl.dylib' if name=='lib/libheroeagl.dylib' else name)).read_bytes(),0o644 if name.endswith('.plist') else 0o755)
        for name,data in {'metal.allow': b'Weather\n' if args.weather_metal else b'# disabled\n',
                          'bt.level':b'8\n' if bt else b'0\n', 'v6-bt-job-mode':b'apply\n' if bt else b'off\n',
                          'cam.level':b'0\n', 'cam.media':b'0\n', 'v52-repair-mode':b'apply\n'}.items(): put(name,data,0o644)
        if bt: put('bt-murata.hcd',fw,0o644)
        blob, entries, ident=drop.pack(items)
    require(all(path.startswith('/private/var/herolte/') for path,_,_ in entries),'Unexpected destination')
    require(len({p for p,_,_ in entries})==len(entries),'Duplicate package paths')
    output=args.output.resolve(); output.mkdir(parents=True,exist_ok=False)
    (output/'v6-userspace.bin').write_bytes(blob)
    report={'source_commit':revision,'package_id':ident,'sha256':sha(blob),'bytes':len(blob),'bt_variant':args.variant,'weather_metal':args.weather_metal,'camera_enabled':False,'entries':[{'path':p,'mode':oct(m),'bytes':len(d),'sha256':sha(d)} for p,m,d in entries]}
    (output/'manifest.json').write_text(json.dumps(report,indent=2)+'\n')
    print('Offline package verified:',output,'\nNo device writes. Live backup and geometry validation still required.')

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('artifact',type=pathlib.Path); p.add_argument('output',type=pathlib.Path); p.add_argument('--firmware',type=pathlib.Path); p.add_argument('--variant',choices=FW); p.add_argument('--weather-metal',action='store_true')
    try: build(p.parse_args())
    except (ValueError,OSError,subprocess.SubprocessError) as e: p.exit(1,'STOP: '+str(e)+'\n')
if __name__=='__main__': main()
