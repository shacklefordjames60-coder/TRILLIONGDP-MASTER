"""Simulation-only verified SQLite backup and no-clobber recovery.
Caller supplies external authenticated anchor, policy and expected bindings.
The destination directory must be controlled by the reviewer. No real authorization.
"""
import os,sqlite3,tempfile
from contextlib import closing
from pathlib import Path
import anchor29 as A

def restore_verified(source,destination,raw_anchor,**trust):
 A.require(not source.in_transaction,'source transaction active')
 dest=Path(destination);A.require(dest.parent.is_dir(),'destination directory missing')
 A.require(not os.path.lexists(dest),'destination already exists')
 fd,name=tempfile.mkstemp(prefix='.cmie-restore-',suffix='.sqlite',dir=dest.parent);os.close(fd)
 try:
  with closing(sqlite3.connect(name)) as b:
   source.backup(b)
   A.require(b.execute('PRAGMA integrity_check').fetchall()==[('ok',)],'SQLite integrity failure')
   out=A.verify_snapshot(b,raw_anchor,**trust)
   A.require(not out['gate_opened'],'production prohibited')
   b.execute('PRAGMA journal_mode=DELETE')
  with open(name,'rb') as f:os.fsync(f.fileno())
  # No overwrite, including symlinks. File and directory sync make publication durable
  # under normal POSIX local-filesystem assumptions.
  os.link(name,dest)
  dfd=os.open(dest.parent,os.O_RDONLY|os.O_DIRECTORY)
  try:os.fsync(dfd)
  finally:os.close(dfd)
  return {'status':'SIMULATION_RESTORED','gate_opened':False,'certified_artifacts':0,'tip':out['tip']}
 finally:
  for suffix in ('','-journal','-wal','-shm'):
   try:os.unlink(name+suffix)
   except FileNotFoundError:pass
