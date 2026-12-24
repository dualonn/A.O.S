"""python render_queue.py <work dir> <out dir> <units.txt> [workers] [names,...]: renders and packs every unit that has no .unit file yet, animals first.
Stop it whenever you like (or make a file called STOP in the work dir): it carries on where it left off. The rendered pages are deleted once packed."""
import sys,os,re,subprocess,shutil,threading,time
H=os.path.dirname(os.path.abspath(__file__)); work,out,data=sys.argv[1:4]; N=int(sys.argv[4]) if len(sys.argv)>4 else 2; B=r"C:\Program Files\Blender Foundation\Blender 5.3\blender.exe"; LOW=0   # not a low priority: Windows then hardly lets Blender run at all
SAME={"EnemyClubman"}   # drawn as another unit
ids=[m for m in re.findall(r"^unit (\S+)",open(data,encoding="utf8").read(),re.M) if m not in SAME]+["Trade"+k for k in("Horsecaravan","Oxwagon","Wagontrain","Steamtrain","Maglevfreighter","Hoverfreighter")]+["VillagerA","VillagerB","VillagerC"]+[f"Ship{i}" for i in range(7)]+[f"Fishing{i}" for i in range(4)]+["SeaWhale","SeaGlassRay","SeaShoal","SeaOysters"]
rank=lambda n:0 if n.startswith(("Wild_","Villager")) else 1 if n.startswith(("Trade","Ship","Fishing","SeaWhale","SeaGlass","SeaShoal","SeaOyster")) else 2 if n.startswith(("Sea","River")) else 3 if n.startswith("Tamed_") else 4
todo=sorted((n for n in ids if not os.path.exists(f"{out}/{n}.unit")),key=rank); todo=[n for n in sys.argv[5].split(",") if not os.path.exists(f"{out}/{n}.unit")] if len(sys.argv)>5 else todo; lock=threading.Lock(); t0=time.time(); done=[0]; total=len(todo); os.makedirs(work,exist_ok=True); print(total,"to draw",flush=True)
def go(w):
    while not os.path.exists(f"{work}/STOP"):
        with lock: ns=[todo.pop(0) for _ in range(min(5,len(todo)))]
        if not ns: return
        env=dict(os.environ,PYTHONDONTWRITEBYTECODE="1"); r=subprocess.run([B,"-b","--factory-startup","-t","2","-P",f"{H}/render_dirs.py","--",work,",".join(ns)],capture_output=True,text=True,errors="replace",creationflags=LOW,env=env)
        good=[n for n in ns if os.path.exists(f"{work}/{n}/grid.json")]; bad=[n for n in ns if n not in good]
        if bad: print("NOT DRAWN",bad,r.stdout[-900:],r.stderr[-900:],flush=True)
        if good:
            tmp=f"{work}/out{w}"; p=subprocess.run([sys.executable,f"{H}/pack_dirs.py",work,tmp]+good,capture_output=True,text=True,creationflags=LOW,env=env)
            for l in p.stdout.splitlines():
                if l.startswith("CUT"): print(l,flush=True)
            for n in good:
                if os.path.exists(f"{tmp}/{n}.unit"): os.replace(f"{tmp}/{n}.unit",f"{out}/{n}.unit"); shutil.rmtree(f"{work}/{n}"); done[0]+=1
                else: print("NOT PACKED",n,p.stderr[-600:],flush=True)
        print(f"{done[0]}/{total} after {round((time.time()-t0)/60,1)} min:",*good,flush=True)
T=[threading.Thread(target=go,args=(w,)) for w in range(N)]; [t.start() for t in T]; [t.join() for t in T]; print("finished",flush=True)
