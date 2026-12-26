"""Self-contained verification with the supplied 131 exterior rows."""
import os
from pathlib import Path
import subprocess
import sys
import tempfile

base=Path(__file__).resolve().parent
def call(*args,**kw):
    subprocess.run(args,check=True,cwd=base,**kw)
call(sys.executable,'-B',base/'odd.py')
with tempfile.TemporaryDirectory()as tmp:
    def compile_cpp(name):
        dst=Path(tmp)/(name+'.exe')
        call(os.environ.get('CXX','g++'),'-std=c++20','-O3','-march=native',base/(name+'.cpp'),'-o',dst)
        return dst
    tables=Path(tmp)/'three.txt'
    with tables.open('wb')as out:
        call(compile_cpp('three'),base/'profiles.txt',stdout=out)
    call(compile_cpp('mixed'),base/'profiles.txt',tables)
print('All obstruction and three-link tests passed.')
