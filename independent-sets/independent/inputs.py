"""Check or optionally download the nine catalogue inputs for sample.cpp."""
from pathlib import Path
from hashlib import sha256
import gzip
import sys
from urllib.request import urlopen


def prepare(root, download=False):
    result=[]
    for line in Path(__file__).with_name("input.sha256").read_text().splitlines():
        digest, name=line.split()
        n=int(name[1:-3])
        path=root/name
        if not path.exists() and download:
            fname=f"Generated_graphs.{n}.04.sn.cyc4.g6"+(".gz" if n>=30 else "")
            with urlopen("https://houseofgraphs.org/data/snarks/"+fname,timeout=150) as req:
                data=req.read()
            if n>=30:data=gzip.decompress(data)
            if sha256(data).hexdigest()!=digest.lower():
                raise ValueError(f"Downloaded data differ for {name}")
            root.mkdir(parents=True,exist_ok=True)
            with path.open("xb") as f:f.write(data)
        with path.open("rb") as f:
            h=sha256()
            for chunk in iter(lambda:f.read(1<<20),b""):h.update(chunk)
        if h.hexdigest()!=digest.lower():raise ValueError(f"Different input {name}")
        result.append(path)
        print(name, "OK")
    return result


if __name__=="__main__":
    from argparse import ArgumentParser
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("directory",type=Path)
    parser.add_argument("--download",action="store_true")
    parser.add_argument("--run",type=Path,help="Path to the compiled sample executable")
    args=parser.parse_args()
    files=prepare(args.directory,args.download)
    if args.run:
        import subprocess
        cmd=[str(args.run.resolve()),"5",*map(str,files)]
        sys.stdout.flush()
        out=subprocess.run(cmd,capture_output=True,text=True,check=True).stdout
        print(out,end="")
        got=[l.split(" mode ")[-1].split(" nodes ")[0] for l in out.splitlines()]
        ref=Path(__file__).with_name("sample.log").read_text().splitlines()
        expected=[l.split(" mode ")[-1].split(" nodes ")[0] for l in ref]
        if len(got)!=9 or got!=expected or not all(" bad 0 " in x for x in got):
            raise ValueError("Unexpected sample counts or failures")
        print("All nine sample totals agree.")
