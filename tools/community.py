#!/usr/bin/env python3
"""Offline preparation and verification for hero2lte; never writes to a phone."""
import argparse, gzip, hashlib, os, pathlib, plistlib, re, shutil, subprocess, sys, zipfile
P=pathlib.Path
R=P(__file__).resolve().parent.parent
BOOT=41943040
USER_SECTORS=43288840

def need(ok,msg):
    if not ok: raise SystemExit('STOP: '+msg)
def run(*args, **kw):
    return subprocess.run(list(map(str,args)),check=True,**kw)
def text(*args): return run(*args,stdout=subprocess.PIPE,text=True).stdout.strip()
def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(4*1024*1024),b''): h.update(b)
    return h.hexdigest()
def output(p):
    p=P(p).expanduser().resolve()
    need(not p.is_relative_to(R),'Output must be outside the source repository')
    p.mkdir(mode=0o700,parents=True,exist_ok=False)
    return p

def verify_one(d):
    d=P(d).resolve(); head=text('git','-C',R,'rev-parse','HEAD')
    need((d/'SOURCE_COMMIT').read_text().strip()==head,'Artifact revision does not match HEAD')
    found=set()
    for line in (d/'SHA256SUMS').read_text().splitlines():
        m=re.fullmatch(r'([0-9a-f]{64})\s+\*?(.+)',line)
        need(m,'Invalid checksum line')
        h,n=m.groups(); n=n.removeprefix('out/'); p=d/n
        need(n not in found and not P(n).is_absolute() and '..' not in P(n).parts and p.resolve().is_relative_to(d) and p.is_file() and not p.is_symlink(),'Unsafe/missing artifact member: '+n)
        need(sha(p)==h,'Checksum mismatch: '+n); found.add(n)
    need(found,'Empty checksum manifest'); return found

def check():
    for n in ('README.md','xnu/patches/0358-hero2lte-v6-hardware-foundation.patch','xnu/patches/0363-hero2lte-v6-background-budget.patch','tools/herolte-pack-boot.py','tools/v6-prepare-userspace.py'):
        need((R/n).is_file(),'Missing '+n)
    print('Source layout OK. No device checks or full compilation performed.')

def verify(k,m):
    need('kernel.development.herolte' in verify_one(k),'Missing HEROLTE kernel in manifest')
    need({'hero-run','lib/libheroapp.dylib','lib/libhakiosgl.dylib','metal/HeroMetal'}<=verify_one(m),'Incomplete Mesa manifest')
    print('Both artifact manifests and commit identifiers verified; independently confirm successful CI runs.')

def root(ipsw,out):
    need(sys.platform=='darwin','Local root preparation currently requires macOS')
    for t in ('hdiutil','pyimg4','sudo','bash'): need(shutil.which(t),'Missing '+t)
    ipsw=P(ipsw).expanduser().resolve(); need(ipsw.is_file() and not ipsw.is_relative_to(R),'Use a local IPSW outside this repository')
    with zipfile.ZipFile(ipsw) as z:
        m=plistlib.loads(z.read('BuildManifest.plist'))
        need(m.get('ProductBuildVersion')=='20H392' and m.get('ProductVersion')=='16.7.16','Wrong iOS version/build')
        ids=[i for i in m['BuildIdentities'] if i['Info']['DeviceClass'].lower()=='d22ap' and 'Erase' in i['Info'].get('Variant','')]
        need(ids,'Missing D22AP Erase identity')
        keys={'OS':'os.dmg','Cryptex1,SystemOS':'systemos.dmg','Cryptex1,AppOS':'appos.dmg','DeviceTree':'devicetree.im4p'}
        members={n:ids[0]['Manifest'][k]['Info']['Path'] for k,n in keys.items()}
        out=output(out)
        need(shutil.disk_usage(out).free>=80*1024**3,'Allow at least 80 GiB free')
        for n,member in members.items():
            with z.open(member) as src,(out/n).open('xb') as dst: shutil.copyfileobj(src,dst,4*1024*1024)
    run('pyimg4','im4p','extract','-i',out/'devicetree.im4p','-o',out/'d22ap.adt')
    mounted=[]
    def attach(p,readonly=False,nomount=False):
        cmd=['hdiutil','attach','-plist','-nobrowse']
        cmd+=['-nomount'] if nomount else ['-owners','on']
        if readonly: cmd+=['-readonly']
        data=plistlib.loads(run(*cmd,p,stdout=subprocess.PIPE).stdout)
        entities=data['system-entities']; dev=next(e['dev-entry'] for e in entities if 'dev-entry' in e)
        need(re.fullmatch(r'/dev/disk\d+(s\d+)?',dev),'Unexpected disk device'); mounted.append(dev)
        if nomount:
            need(len(entities)==1 and re.fullmatch(r'/dev/disk\d+',dev),'Unexpected raw image partition layout')
            return dev
        paths=[e['mount-point'] for e in entities if 'mount-point' in e]
        need(len(paths)==1,'Expected one mounted volume'); return paths[0]
    def detach():
        dev=mounted[-1]; run('hdiutil','detach',dev); mounted.pop()
    sparse=out/'root.sparseimage'
    try:
        osvol=attach(out/'os.dmg',True); sysvol=attach(out/'systemos.dmg',True); appvol=attach(out/'appos.dmg',True)
        run('hdiutil','create','-size','20480m','-type','SPARSE','-layout','NONE','-fs','Case-sensitive Journaled HFS+','-volname','IOSROOT',sparse)
        rootvol=attach(sparse)
        run('sudo','env','STAGE_ALL_APPS=1','STAGE_FULL=1','bash',R/'tools/a5xelte-stage-ios-root.sh',osvol,sysvol,appvol,rootvol)
        run('sudo','bash',R/'tools/herolte-tune-ios-root.sh',rootvol,'20H392')
        run('sudo','bash',R/'tools/herolte-wallpaper-png.sh',rootvol,out/'wallout')
        while mounted: detach()
        dev=attach(sparse,nomount=True); raw='/dev/r'+dev.removeprefix('/dev/')
        size=0
        with (out/'root.img.gz').open('xb') as dst, gzip.GzipFile(fileobj=dst,mode='wb',compresslevel=1,mtime=0) as gz:
            proc=subprocess.Popen(['sudo','dd','if='+raw,'bs=4m'],stdout=subprocess.PIPE)
            try:
                for b in iter(lambda:proc.stdout.read(4*1024*1024),b''): gz.write(b); size+=len(b)
            finally:
                proc.stdout.close()
                if proc.poll() is None and sys.exc_info()[0] is not None: proc.terminate()
                rc=proc.wait()
            need(rc==0 and size==20480*1024**2,'Unexpected raw root size or dd failure')
        detach()
        (out/'SHA256SUMS').write_text(''.join(f'{sha(out/n)}  {n}\n' for n in ('root.img.gz','d22ap.adt')))
        print('Private base root prepared:',out,'(not a complete install image)')
    finally:
        while mounted:
            dev=mounted.pop(); rc=subprocess.run(['hdiutil','detach',dev]).returncode
            if rc: print('Detach manually:',dev,file=sys.stderr)

def boot(k,stock,donor,args,out):
    k=P(k).resolve(); name='kernel.development.herolte'
    need(name in verify_one(k),'Missing verified kernel')
    stock=P(stock).resolve(); donor=P(donor).resolve(); args=P(args).resolve()
    need(stock.stat().st_size==BOOT,'Expected full BOOT partition backup')
    line=args.read_text().strip(); need(line and '\n' not in line and '\x00' not in line and len(line.encode())<608,'Invalid boot argument length/content')
    loader=R/'shim/herolte/out/xnu_boot.Image'; need(loader.is_file(),'Build loader first')
    out=output(out)
    run(sys.executable,R/'tools/mkadt_herolte.py',out/'hero2lte.adt','--bank2','--bank2-mb','1728','--iphone8','--donor',donor)
    run(sys.executable,R/'tools/mkpayload.py',k/name,out/'hero2lte.adt',out/'payload.bin','--cmdline',line)
    run(sys.executable,R/'tools/herolte-pack-boot.py','pack',stock,loader,out/'boot.img','--append',out/'payload.bin','--partition-size',str(BOOT))
    (out/'SHA256SUMS').write_text(''.join(f'{sha(out/n)}  {n}\n' for n in ('hero2lte.adt','payload.bin','boot.img')))
    print('Offline candidate only:',out)

def preflight(serial):
    need(bool(re.fullmatch(r'[A-Za-z0-9_.:-]+',serial)),'Invalid serial')
    def adb(*args): return text('adb','-s',serial,*args)
    need(adb('get-state')=='recovery','Expected TWRP recovery')
    def shell(cmd): return adb('shell',cmd)
    need(shell('getprop ro.product.device')=='hero2lte','Wrong device codename')
    need(shell('getprop ro.product.model')=='SM-G935F','Wrong model or unconfirmed recovery identity')
    need(shell('cat /sys/class/block/sda5/size')==str(BOOT//512),'Unexpected BOOT geometry')
    need(shell('cat /sys/class/block/sda18/size')==str(USER_SECTORS),'Unexpected USERDATA geometry')
    mounts=shell('cat /proc/mounts')
    need(not re.search(r'(^|[ /])sda18(?:\s|$)|\s/(?:data|sdcard)(?:/|\s)',mounts,re.M),'USERDATA may be mounted')
    print('Read-only identity/geometry preflight passed. No writes; not authorization to flash.')

def main():
    ap=argparse.ArgumentParser(description=__doc__); sp=ap.add_subparsers(dest='cmd',required=True)
    sp.add_parser('check'); v=sp.add_parser('verify'); v.add_argument('kernel'); v.add_argument('mesa')
    p=sp.add_parser('root'); p.add_argument('ipsw'); p.add_argument('output')
    p=sp.add_parser('boot'); [p.add_argument(n) for n in ('kernel','stock','donor','args','output')]
    p=sp.add_parser('preflight'); p.add_argument('--serial',required=True)
    a=ap.parse_args()
    if a.cmd=='check': check()
    elif a.cmd=='verify': verify(a.kernel,a.mesa)
    elif a.cmd=='root': root(a.ipsw,a.output)
    elif a.cmd=='boot': boot(a.kernel,a.stock,a.donor,a.args,a.output)
    else: preflight(a.serial)
if __name__=='__main__': main()
