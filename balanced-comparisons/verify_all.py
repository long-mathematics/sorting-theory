"""Run all exact checks with a stock Python installation, including the replays."""
from pathlib import Path
import subprocess,sys
here=Path(__file__).resolve().parent/'verify'
for name in ('check','adaptive_check','replay','adaptive_replay','locality_check',
             'front_check','front_replay','rectangle_check','rectangle_replay',
             'boundary/check','winner-check','second-check','coupon-check','examples'):
    print('Running', name+'.py',flush=True)
    subprocess.run([sys.executable,'-I','-S','-B',str(here/(name+'.py'))],
                   cwd=here,check=True)
print('All checks completed successfully.')
