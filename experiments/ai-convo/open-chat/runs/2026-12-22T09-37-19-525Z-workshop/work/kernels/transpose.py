import sys
sys.path.insert(0,'/work/B')
import gen
_p=gen.build(list(range(8)),L=1)
def program(row,col): return _p(row,col)
