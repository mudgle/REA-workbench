import json, sys
import openc166.sim as s
img=open(r"C:\REA\ck_bootapp5.bin","rb").read()
board=r"C:\REA\boottrace5.json"
sim=s.Simulator(img,board=board)
sim.watchdog_frozen=True
calls=[]
def cond(sim):
    # will be called at breakpoint
    r0=sim.r[0]; r3=sim.r[3]; r1=sim.r[1]; r6=sim.r[6]
    dpp=[sim.sfr[d] for d in ("DPP0","DPP1","DPP2","DPP3")]
    calls.append((sim.pc,sim.instructions,r0,r3,r1,r6,dpp))
    return False  # don't stop
sim.break_at(0x1584, condition=cond)
reason=None
for i in range(30):
    st=sim.run(max_instructions=200000)
    reason=st.reason
    if st.reason!="breakpoint":
        print("stop",st.reason,hex(sim.pc),sim.instructions)
        if st.reason!="breakpoint": break
print("calls",len(calls))
for c in calls:
    print("pc=%X instr=%d r0=%04X r3=%04X r1=%04X r6=%04X DPP=%s"%(c[0],c[1],c[2],c[3],c[4],c[5],[hex(x) for x in c[6]]))
sim.close()
