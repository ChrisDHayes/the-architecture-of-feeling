"""Fail-closed Pages staging. No deploy or repository writes. Python standard library."""
from pathlib import Path, PurePosixPath
import argparse, hashlib, json, shutil, tempfile
BASE = 'ad7de1b0d8fce24a89097382fe985281d1ba9b97'
LEGACY = {'index.html':'ff897e122c946d094ec44620f91394b66b160265','archive/v2-9/index.html':'ed955f90f2afca08a87301375d2471bb58464816','previews/v3-measured-beta/index.html':'dbb79ca5ed1727c79fa39d0a9ec205149250b389','previews/v3-1-measured-dna/index.html':'b9524507b1c076108f6a17a6ea86d6b2b18f6192','previews/v3-2-listener-reach/index.html':'7a988340fee1e12a6b9033d38e7f5bd73a1f7418','research/acousticbrainz/Measured_Evidence_Lab.html':'018a2abd1d976b78dfb8611dc1e8b013fac029a1','research/acousticbrainz/preview_manifest.json':'5029a9b64c76f6ab3334d5752c063b52740e37b7'}
ENTRY='releases/v4.0/index.html'
def sha256(b):return hashlib.sha256(b).hexdigest()
def git_blob(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def read_safe(root,name):
    p=PurePosixPath(name)
    if not name or p.is_absolute() or '..' in p.parts or p.as_posix()!=name or '\\' in name:raise ValueError('Unsafe path: '+name)
    f=root.joinpath(*p.parts)
    if any(x.is_symlink() for x in [f,*f.parents] if x==root or root in x.parents):raise ValueError('Symlink: '+name)
    if not f.is_file():raise ValueError('Missing file: '+name)
    b=f.read_bytes()
    if not b:raise ValueError('Empty file: '+name)
    return b
def stage(repo,output,expected_edition=None):
    repo=repo.resolve(); output=output.resolve(); root=repo/'docs'; m=json.loads((repo/'release/pages-release.json').read_text())
    if m['schema']!='aof.pages.release.v1' or m['base_commit']!=BASE or m['legacy_git_blobs']!=LEGACY or m['v4_entry']!=ENTRY:raise ValueError('Unexpected release contract')
    edition=m['active_edition']
    if edition not in ('v3.2','v4.0') or (expected_edition and edition!=expected_edition):raise ValueError('Edition approval mismatch')
    approved=m.get('v4_assets_approved')
    if type(approved) is not bool or (edition=='v4.0' and not approved):raise ValueError('V4 assets not approved')
    if output.exists():raise ValueError('Output must not already exist')
    if output==root or root in output.parents:raise ValueError('Output inside source tree')
    files={}
    for name,h in LEGACY.items():
        b=read_safe(root,name)
        if git_blob(b)!=h:raise ValueError('Legacy content mismatch: '+name)
        files[name]=b
    if approved:
        new=m['v4_sha256']
        if not new or ENTRY not in new or set(new)&set(LEGACY):raise ValueError('Invalid V4 allowlist')
        for name,h in new.items():
            if not name.startswith(('releases/v4.0/','research/essay/','research/v4/','design/')):raise ValueError('Unexpected V4 path: '+name)
            b=read_safe(root,name)
            if sha256(b)!=h:raise ValueError('V4 hash mismatch: '+name)
            files[name]=b
        if edition=='v4.0':files['index.html']=files[ENTRY]
    files['.nojekyll']=b''
    output.parent.mkdir(parents=True,exist_ok=True)
    tmp=Path(tempfile.mkdtemp(prefix='aof-stage-',dir=output.parent))
    try:
        for name,b in files.items():
            f=tmp/name;f.parent.mkdir(parents=True,exist_ok=True);f.write_bytes(b)
        assert {p.relative_to(tmp).as_posix() for p in tmp.rglob('*') if p.is_file()}==set(files)
        tmp.rename(output)
    finally:
        if tmp.exists():shutil.rmtree(tmp)
    return {'edition':edition,'files':len(files),'root_sha256':sha256(files['index.html']),'paths':sorted(files)}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--repo',type=Path,default=Path('.'));p.add_argument('--output',type=Path,default=Path('_public_site'));p.add_argument('--expect-edition',choices=['v3.2','v4.0']);a=p.parse_args();print(json.dumps(stage(a.repo,a.output,a.expect_edition),indent=2))
