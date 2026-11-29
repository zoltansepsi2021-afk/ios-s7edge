/* HERO2LTE V5.2 userspace repair: generated from exact verified plist preimages.
 * Runs only inside root autorun and only on an explicit local mode file.
 * No kernel changes, no raw filesystem writes, no network listener.
 */
#ifndef HERO_V52_REPAIR_H
#define HERO_V52_REPAIR_H
#include <sys/types.h>
#include <sys/stat.h>
#include <sys/file.h>
#include <fcntl.h>
#include <unistd.h>
#include <errno.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#if defined(V52R_TEST)
#include <openssl/sha.h>
#define V52R_SHA(p,n,d) SHA256((p),(n),(d))
#define V52R_OWNER getuid()
#else
#include <CommonCrypto/CommonDigest.h>
#include <copyfile.h>
#define V52R_SHA(p,n,d) CC_SHA256((p),(CC_LONG)(n),(d))
#define V52R_OWNER 0
#endif

#ifndef V52R_BASE
#define V52R_BASE "/private/var/herolte"
#endif

struct v52r_span {
    size_t offset, length;
    const unsigned char *before, *after;
};
struct v52r_target {
    const char *path;
    size_t size;
    const unsigned char *before_hash, *after_hash;
    const struct v52r_span *spans;
    size_t span_count;
};

/* Generated data follows. */
static const unsigned char v52r_0_fromhash[] = {0xaa,0xac,0xdf,0xd1,0xf0,0xb9,0xb2,0xb7,0xc9,0x97,0x89,0x6c,0xa4,0x9c,0x56,0x77,0x2f,0x0c,0xb6,0x91,0x2c,0x1f,0x9e,0xdf,0x01,0x1a,0xd1,0x2b,0x3c,0x30,0x8e,0x45};
static const unsigned char v52r_0_tohash[] = {0xbd,0x72,0x58,0xc4,0xd4,0x80,0x16,0xfb,0x08,0x4f,0x95,0xa1,0x78,0x0c,0xe1,0x17,0xa0,0x4f,0xb1,0x87,0xd3,0x64,0x5e,0x7d,0x50,0x7c,0x19,0x71,0xf0,0x2e,0xcf,0x75};
static const unsigned char v52r_0_from[] = {0x2f,0x2f,0x53,0x79,0x73,0x74,0x65,0x6d,0x2f,0x43,0x72,0x79,0x70,0x74,0x65,0x78,0x65,0x73,0x2f,0x41,0x70,0x70,0x2f,0x75,0x73,0x72,0x2f,0x6c,0x69,0x62,0x65,0x78,0x65,0x63,0x2f,0x77,0x65,0x62,0x62,0x6f,0x6f,0x6b,0x6d,0x61,0x72,0x6b,0x73,0x64};
static const unsigned char v52r_0_to[] = {0x1a,0x2f,0x75,0x73,0x72,0x2f,0x6c,0x69,0x62,0x65,0x78,0x65,0x63,0x2f,0x77,0x65,0x62,0x62,0x6f,0x6f,0x6b,0x6d,0x61,0x72,0x6b,0x73,0x64,0x0f,0x0f,0x0f,0x0f,0x0f,0x0f,0x0f,0x0f,0x0f,0x0f,0x0f,0x0f,0x0f,0x0f,0x0f,0x0f,0x0f,0x0f,0x0f,0x0f,0x0f};
static const struct v52r_span v52r_0_spans[] = {{282619,48,v52r_0_from,v52r_0_to}};
static const unsigned char v52r_1_fromhash[] = {0xa8,0x0e,0xb3,0x12,0x41,0xe1,0x51,0x49,0x90,0xa3,0x01,0xa3,0xd8,0x78,0xa8,0xdd,0x81,0xa5,0x14,0x98,0x03,0x86,0xfe,0xf4,0x7e,0x16,0x9e,0xbb,0x5b,0xeb,0x31,0x5e};
static const unsigned char v52r_1_tohash[] = {0x6d,0x35,0xbe,0xc8,0x10,0x02,0xd1,0x91,0xf4,0xb8,0xe7,0xef,0xda,0x36,0x06,0x8d,0x27,0xfe,0xdd,0xe8,0x87,0xc0,0xb1,0xf2,0x3c,0x29,0x7d,0xbe,0xab,0x01,0xa9,0xff};
static const unsigned char v52r_1_from[] = {0x2f,0x2f,0x53,0x79,0x73,0x74,0x65,0x6d,0x2f,0x43,0x72,0x79,0x70,0x74,0x65,0x78,0x65,0x73,0x2f,0x41,0x70,0x70,0x2f,0x75,0x73,0x72,0x2f,0x6c,0x69,0x62,0x65,0x78,0x65,0x63,0x2f,0x77,0x65,0x62,0x62,0x6f,0x6f,0x6b,0x6d,0x61,0x72,0x6b,0x73,0x64};
static const unsigned char v52r_1_to[] = {0x1a,0x2f,0x75,0x73,0x72,0x2f,0x6c,0x69,0x62,0x65,0x78,0x65,0x63,0x2f,0x77,0x65,0x62,0x62,0x6f,0x6f,0x6b,0x6d,0x61,0x72,0x6b,0x73,0x64,0x0f,0x0f,0x0f,0x0f,0x0f,0x0f,0x0f,0x0f,0x0f,0x0f,0x0f,0x0f,0x0f,0x0f,0x0f,0x0f,0x0f,0x0f,0x0f,0x0f,0x0f};
static const struct v52r_span v52r_1_spans[] = {{131,48,v52r_1_from,v52r_1_to}};
static const struct v52r_target v52r_targets[] = {
    {"/System/Library/xpc/launchd.plist", 794685, v52r_0_fromhash, v52r_0_tohash, v52r_0_spans, 1},
    {"/System/Library/LaunchDaemons/com.apple.WebBookmarks.webbookmarksd.plist", 1401, v52r_1_fromhash, v52r_1_tohash, v52r_1_spans, 1},
};

static int v52r_read_all(int fd, unsigned char *buf, size_t size)
{
    size_t pos = 0;
    while (pos < size) {
        ssize_t got = pread(fd, buf + pos, size - pos, (off_t)pos);
        if (got < 0 && errno == EINTR) continue;
        if (got <= 0) return -1;
        pos += (size_t)got;
    }
    return 0;
}

static int v52r_write_all(int fd, const unsigned char *buf, size_t size)
{
    size_t pos = 0;
    while (pos < size) {
        ssize_t got = pwrite(fd, buf + pos, size - pos, (off_t)pos);
        if (got < 0 && errno == EINTR) continue;
        if (got <= 0) return -1;
        pos += (size_t)got;
    }
    return 0;
}

/* return 0 = source, 1 = already at destination, -1 = unrecognized/error */
static int v52r_state(int fd, const struct v52r_target *t, int undo,
                      unsigned char *buf, struct stat *st)
{
    unsigned char digest[32];
    if (fstat(fd, st) || !S_ISREG(st->st_mode) || st->st_uid != V52R_OWNER ||
        st->st_nlink != 1 || st->st_size < 0 || (uint64_t)st->st_size != t->size ||
        v52r_read_all(fd, buf, t->size)) return -1;
    if (!V52R_SHA(buf, t->size, digest)) return -1;
    if (!memcmp(digest, undo ? t->before_hash : t->after_hash, 32)) return 1;
    if (!memcmp(digest, undo ? t->after_hash : t->before_hash, 32)) return 0;
    return -1;
}

static int v52r_update(const struct v52r_target *t, int undo, int logfd, int dry)
{
    int ret = -1, in = -1, tmp = -1, check = -1, state;
    unsigned char *buf = NULL, digest[32];
    struct stat original, copied, current;
    char *tempname = NULL;
    int temp_created = 0;

    in = open(t->path, O_RDONLY | O_NOFOLLOW | O_CLOEXEC);
    if (in < 0) goto out;
    buf = malloc(t->size);
    if (!buf) goto out;
    state = v52r_state(in, t, undo, buf, &original);
    if (state < 0) goto out;
    if (state == 1 || dry) {
        dprintf(logfd, "V52R %s %s\n", t->path,
                state == 1 ? "already correct" : "preimage verified");
        ret = 0;
        goto out;
    }

    /* Modify only the prevalidated byte spans, then verify the full output. */
    for (size_t i = 0; i < t->span_count; i++) {
        const struct v52r_span *s = &t->spans[i];
        const unsigned char *from = undo ? s->after : s->before;
        const unsigned char *to = undo ? s->before : s->after;
        if (s->offset > t->size || s->length > t->size - s->offset ||
            memcmp(buf + s->offset, from, s->length)) goto out;
        memcpy(buf + s->offset, to, s->length);
    }
    if (!V52R_SHA(buf, t->size, digest) ||
        memcmp(digest, undo ? t->before_hash : t->after_hash, 32)) goto out;

    /* Same-directory rename is journaled by the mounted filesystem.
     * Do not truncate the live file; preserve metadata on the temporary copy.
     */
    tempname = malloc(strlen(t->path) + sizeof(".v52r.XXXXXX"));
    if (!tempname) goto out;
    sprintf(tempname, "%s.v52r.XXXXXX", t->path);
    tmp = mkstemp(tempname);
    if (tmp < 0) goto out;
    temp_created = 1;
#if !defined(V52R_TEST)
    if (fcopyfile(in, tmp, NULL, COPYFILE_ALL)) goto out;
#endif
    if (fchown(tmp, original.st_uid, original.st_gid) ||
        fchmod(tmp, original.st_mode & 07777) ||
        v52r_write_all(tmp, buf, t->size) ||
        ftruncate(tmp, (off_t)t->size) ||
        fsync(tmp) ||
        v52r_state(tmp, t, undo, buf, &copied) != 1 ||
        copied.st_uid != original.st_uid || copied.st_gid != original.st_gid ||
        (copied.st_mode & 07777) != (original.st_mode & 07777)) goto out;

    /* Refuse to replace a file changed since our initial verification. */
    check = open(t->path, O_RDONLY | O_NOFOLLOW | O_CLOEXEC);
    if (check < 0 || v52r_state(check, t, undo, buf, &current) != 0 ||
        current.st_dev != original.st_dev || current.st_ino != original.st_ino)
        goto out;
    if (rename(tempname, t->path)) goto out;
    temp_created = 0;
    ret = 0;
    dprintf(logfd, "V52R %s %s; reboot for launchd cache\n", t->path,
            undo ? "restored" : "repaired");
out:
    if (ret) dprintf(logfd, "V52R STOP %s (unexpected preimage, permissions or I/O; errno=%d)\n",
                     t->path, errno);
    if (temp_created) unlink(tempname);
    if (check >= 0) close(check);
    if (tmp >= 0) close(tmp);
    if (in >= 0) close(in);
    free(tempname);
    free(buf);
    return ret;
}

static void hero_v52_repair(void)
{
    int modefd, logfd, undo, n;
    char mode[16] = {0};
    struct stat st;
#if !defined(V52R_TEST)
    if (geteuid() != 0 || strcmp(getprogname(), "autorun")) return;
#endif
    modefd = open(V52R_BASE "/v52-repair-mode", O_RDONLY | O_NOFOLLOW | O_CLOEXEC);
    if (modefd < 0) return;
    if (fstat(modefd, &st) || !S_ISREG(st.st_mode) || st.st_uid != V52R_OWNER ||
        (st.st_mode & 022) || st.st_size < 1 || st.st_size >= (off_t)sizeof(mode)) {
        close(modefd);
        return;
    }
    n = (int)read(modefd, mode, sizeof(mode)-1);
    close(modefd);
    if (n == 6 && !memcmp(mode, "apply\n", 6)) undo = 0;
    else if (n == 9 && !memcmp(mode, "rollback\n", 9)) undo = 1;
    else return;
    logfd = open(V52R_BASE "/v52-repair.log",
                 O_WRONLY | O_APPEND | O_CREAT | O_NOFOLLOW | O_CLOEXEC, 0600);
    if (logfd < 0) return;
    if (fstat(logfd, &st) || !S_ISREG(st.st_mode) || st.st_uid != V52R_OWNER ||
        st.st_nlink != 1 || flock(logfd, LOCK_EX | LOCK_NB)) {
        close(logfd);
        return;
    }
    dprintf(logfd, "V52R %s: preflight\n", undo ? "rollback" : "apply");
    int ok = 1;
    for (size_t i = 0; i < sizeof(v52r_targets)/sizeof(v52r_targets[0]); i++)
        if (v52r_update(&v52r_targets[i], undo, logfd, 1)) { ok = 0; break; }
    if (ok) {
        for (size_t i = 0; i < sizeof(v52r_targets)/sizeof(v52r_targets[0]); i++)
            if (v52r_update(&v52r_targets[i], undo, logfd, 0)) { ok = 0; break; }
    }
    dprintf(logfd, "V52R %s\n", ok ? "COMPLETE" : "STOP (retry/rollback after inspection)");
    fsync(logfd);
    close(logfd);
}
#undef V52R_SHA
#undef V52R_OWNER
#endif
