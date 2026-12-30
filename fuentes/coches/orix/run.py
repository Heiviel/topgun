import sys,os,runpy
sys.argv=sys.argv[sys.argv.index('--')+1:];sys.path.insert(0,os.getcwd())
runpy.run_path(sys.argv[0],run_name='__main__')
