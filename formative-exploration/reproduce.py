"""Generate all figures and comparisons in separate output directories.
Default: archived numerical inputs. --fresh: run simulations in a disposable copy.
"""
import argparse, os, shutil, subprocess, sys, tempfile
from pathlib import Path
root=Path(__file__).resolve().parent
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--fresh',action='store_true');args=p.parse_args()
def run(cmd,cwd): subprocess.run(cmd,cwd=cwd,check=True,env={**os.environ,'MPLBACKEND':'Agg'})
with tempfile.TemporaryDirectory(prefix='preference-reproduction-') as d:
    work=Path(d)/'project';shutil.copytree(root,work,ignore=shutil.ignore_patterns('regenerated_*','__pycache__'))
    if args.fresh:
        run([sys.executable,'network_sim.py'],work)
        for source,output in [('replicate_network.cpp','network_replication.csv'),('replication/choice_set_original/sim.cpp','replication/choice_set_original/results.csv'),('replication/welfare_original/sim.cpp','replication/welfare_original/results.csv'),('replication/welfare_original/robust.cpp','replication/welfare_original/robust.csv'),('replication/independent_supplementary/replicate.cpp','replication/independent_supplementary/replication.csv')]:
            exe=Path(d)/'sim';run(['c++','-O3','-std=c++17',source,'-o',str(exe)],work)
            with (work/output).open('w') as f: subprocess.run([str(exe)],cwd=work,stdout=f,check=True)
    for script in ['plot_formation.py','plot_network.py','plot_recovery.py','reconstruct_figures.py','reconstruct_comparisons.py']: run([sys.executable,script],work)
    for name in ['formation_mechanism.pdf','network_finite_horizon.pdf','section5_recovery.pdf']: shutil.copy2(work/'figures'/name,work/'regenerated_figures'/name)
    for folder in ['regenerated_figures','regenerated_comparisons']:
        dest=root/(folder+('_fresh' if args.fresh else ''));shutil.copytree(work/folder,dest,dirs_exist_ok=True)
    if args.fresh:
        dest=root/'regenerated_simulations_fresh'; dest.mkdir(exist_ok=True)
        for name in ['network_sim.csv','network_replication.csv','replication/choice_set_original/results.csv','replication/welfare_original/results.csv','replication/welfare_original/robust.csv','replication/independent_supplementary/replication.csv']:
            path=dest/name;path.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(work/name,path)
print('Done; reference files unchanged.')
