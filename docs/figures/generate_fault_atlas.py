#!/usr/bin/env python3
"""Generate original educational fault-analysis figures for the GeoScan3D guides.
All plotted datasets are synthetic/conceptual unless a photo is separately credited.
"""
import os, sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle, FancyArrowPatch, Circle
from mpl_toolkits.mplot3d import Axes3D  # noqa: F401

OUT = sys.argv[1] if len(sys.argv) > 1 else "build/guides/figures"
os.makedirs(OUT, exist_ok=True)
plt.rcParams.update({"figure.dpi": 150, "savefig.dpi": 180, "font.size": 9,
                     "axes.titlesize": 11, "axes.labelsize": 9})
def finish(fig, name):
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, name + ".png"), bbox_inches="tight", facecolor="white")
    plt.close(fig)
def arrow(ax, a, b, text=None, color="black"):
    ax.annotate("", xy=b, xytext=a, arrowprops=dict(arrowstyle="->", lw=1.8, color=color))
    if text: ax.text((a[0]+b[0])/2, (a[1]+b[1])/2, text, color=color, ha="center")

# VOLUME 1: fault types, orientation, kinematics and field interpretation
fig, axs = plt.subplots(2, 2, figsize=(11, 7))
titles = ["Normal (dip-slip)", "Reverse / thrust", "Dextral strike-slip", "Sinistral strike-slip"]
for ax, title in zip(axs.flat, titles):
    ax.set_title(title); ax.set_xlim(0,10); ax.set_ylim(0,6); ax.axis("off")
    ax.add_patch(Rectangle((.5,.7),9,4.2,facecolor="#ead8b2",edgecolor="0.3"))
    for y in [1.5,2.5,3.5,4.5]:
        ax.plot([.5,9.5],[y,y],color="#8b6f47",lw=1.2)
    if "Normal" in title:
        ax.plot([3,6],[4.8,.7],color="black",lw=2)
        arrow(ax,(6.8,3.5),(7.7,2.2),"HW down")
        arrow(ax,(2.0,2.0),(2.8,3.2),"FW")
    elif "Reverse" in title:
        ax.plot([3,6],[.7,4.8],color="black",lw=2)
        arrow(ax,(6.8,2.0),(7.8,3.5),"HW up")
        arrow(ax,(2.0,3.8),(2.8,2.7),"FW")
    else:
        ax.plot([5,5],[.7,4.9],color="black",lw=2)
        if "Dextral" in title:
            arrow(ax,(2,3.2),(4,3.2),""); arrow(ax,(8,2.2),(6,2.2),"")
        else:
            arrow(ax,(4,2.2),(2,2.2),""); arrow(ax,(6,3.2),(8,3.2),"")
        ax.text(5,5.2,"Plan view",ha="center")
    ax.text(.7,.25,"Schematic — not to scale",fontsize=7,color="0.35")
finish(fig,"V1_01_fault_kinematic_classes")

fig, axs = plt.subplots(1,2,figsize=(10,4.5))
for ax, title, sense in [(axs[0],"Right-lateral / dextral",1),(axs[1],"Left-lateral / sinistral",-1)]:
    ax.set_title(title); ax.set_xlim(0,10); ax.set_ylim(0,7); ax.axis("off")
    ax.add_patch(Polygon([[.5,1],[4.8,1],[4.8,6],[.5,6]],fc="#ead8b2",ec="0.3"))
    ax.add_patch(Polygon([[5.2,1],[9.5,1],[9.5,6],[5.2,6]],fc="#ead8b2",ec="0.3"))
    ax.plot([5,5],[.5,6.5],color="crimson",lw=2)
    if sense==1:
        arrow(ax,(2,3),(4,3)); arrow(ax,(8,4),(6,4))
    else:
        arrow(ax,(4,4),(2,4)); arrow(ax,(6,3),(8,3))
    ax.text(5,.25,"Fault trace",ha="center",color="crimson")
finish(fig,"V1_02_strike_slip_sense")

fig, ax = plt.subplots(figsize=(8,5))
ax.set_title("Near-vertical fault plane: map view vs cross-section")
ax.set_xlim(0,10); ax.set_ylim(0,7); ax.axis("off")
ax.add_patch(Rectangle((.5,.7),4.1,5.4,fc="#e8d5ae",ec="0.3"))
ax.plot([2.6,2.6],[.7,6.1],color="crimson",lw=3)
arrow(ax,(1.2,3.3),(2.2,3.3)); arrow(ax,(4,3.3),(3,3.3))
ax.text(2.6,6.35,"Map view",ha="center")
ax.add_patch(Rectangle((5.4,.7),4.1,5.4,fc="#e8d5ae",ec="0.3"))
ax.plot([7.4,7.6],[.7,6.1],color="crimson",lw=3)
for y in [1.8,2.8,3.8,4.8]: ax.plot([5.4,9.5],[y,y],color="#8b6f47")
ax.text(7.5,6.35,"Section view",ha="center")
ax.text(5,.2,"Dip close to 90°; strike-slip displacement is mainly horizontal",ha="center")
finish(fig,"V1_03_vertical_fault_geometry")

fig = plt.figure(figsize=(7,6)); ax=fig.add_subplot(111,projection="polar")
ax.set_title("Lower-hemisphere stereonet concept: poles to fault planes",pad=18)
ax.set_theta_zero_location("N"); ax.set_theta_direction(-1); ax.set_rlim(0,1)
theta=np.deg2rad([20,35,48,62,110,128,145,220,245,270,300,330])
r=np.array([.35,.48,.62,.75,.42,.55,.68,.38,.58,.72,.47,.63])
ax.scatter(theta,r,s=36)
for rr in [.25,.5,.75,1]: ax.plot(np.linspace(0,2*np.pi,200),np.full(200,rr),color="0.8",lw=.6)
finish(fig,"V1_04_fault_orientation_stereonet")

fig=plt.figure(figsize=(7,5)); ax=fig.add_subplot(111,projection="polar")
ax.set_title("Fault strike rose diagram (illustrative frequency)")
angles=np.deg2rad(np.arange(0,180,15)); vals=np.array([2,4,8,12,7,3,2,5,9,6,3,2])
ax.bar(angles,vals,width=np.deg2rad(13),bottom=0,alpha=.8)
ax.set_theta_zero_location("N"); ax.set_theta_direction(-1)
finish(fig,"V1_05_fault_strike_rose")

fig, ax=plt.subplots(figsize=(8,5))
ax.set_title("Slickenline rake on a fault plane")
ax.set_xlim(0,10); ax.set_ylim(0,7); ax.axis("off")
ax.add_patch(Polygon([[2,1],[8,2],[8,6],[2,5]],fc="#d9d9d9",ec="0.2"))
for y in np.linspace(1.7,4.8,7): ax.plot([2.4,7.6],[y,y+.7],color="#555",lw=.8)
arrow(ax,(3,2),(6.8,4.1),"slip line")
ax.text(5,6.3,"Rake λ measured within the fault plane",ha="center")
ax.text(5,.45,"Record trend, plunge, rake and movement sense separately",ha="center")
finish(fig,"V1_06_slickenside_rake")

fig, ax=plt.subplots(figsize=(10,5))
ax.set_title("Fault-zone architecture: core, damage zone and host rock")
ax.set_xlim(0,12); ax.set_ylim(0,6); ax.axis("off")
ax.add_patch(Rectangle((.5,.7),11,4.5,fc="#ead8b2",ec="0.3"))
ax.add_patch(Rectangle((4.3,.7),3.4,4.5,fc="#d9c2a0",ec="none"))
ax.add_patch(Rectangle((5.1,.7),1.8,4.5,fc="#8d8d8d",ec="black"))
ax.add_patch(Rectangle((5.55,.7),.9,4.5,fc="#5b4b42",ec="black"))
for x in np.linspace(4.5,5.0,7): ax.plot([x,x+.4],[.9,4.9],color="crimson",lw=.6)
for x in np.linspace(7.1,7.6,7): ax.plot([x,x+.3],[1,4.8],color="crimson",lw=.6)
ax.text(1.2,5.45,"Host rock"); ax.text(4.35,5.45,"Damage zone"); ax.text(5.2,5.0,"Fault core")
ax.text(8.2,3.1,"Fractures / subsidiary faults",ha="center")
finish(fig,"V1_07_fault_zone_architecture")

fig, axs=plt.subplots(1,2,figsize=(10,4.5))
for ax,title,listric in [(axs[0],"Planar fault",False),(axs[1],"Listric fault",True)]:
    ax.set_title(title); ax.set_xlim(0,10); ax.set_ylim(0,6); ax.axis("off")
    for y in [1.2,2.2,3.2,4.2,5.2]: ax.plot([.5,9.5],[y,y],color="#9b7b50")
    if listric:
        x=np.linspace(3,6,100); y=5.5-1.6*(x-3)/3-1.8*((x-3)/3)**2
        ax.plot(x,y,color="crimson",lw=2.5)
    else: ax.plot([3,6],[5.5,.8],color="crimson",lw=2.5)
    ax.text(5,.3,"Displacement / rollover geometry",ha="center",fontsize=8)
finish(fig,"V1_08_planar_listric_faults")

fig, ax=plt.subplots(figsize=(9,5))
ax.set_title("Relay ramp and fault linkage (conceptual map view)")
ax.set_xlim(0,10); ax.set_ylim(0,6); ax.axis("off")
ax.plot([.5,4.6],[1.2,4.9],lw=3,color="crimson"); ax.plot([5.4,9.5],[1.1,4.7],lw=3,color="crimson")
ax.add_patch(Polygon([[4.4,3.5],[5.6,3.8],[5.6,2.1],[4.4,1.8]],fc="#d7c6a0",ec="0.3"))
ax.text(5,3,"Relay\nramp",ha="center",va="center")
arrow(ax,(1,1),(3,2)); arrow(ax,(7,4),(9,5))
finish(fig,"V1_09_relay_ramp")

fig, ax=plt.subplots(figsize=(10,5))
ax.set_title("Synthetic 2D seismic section: reflector offset across a fault")
x=np.linspace(0,10,700); z=np.linspace(0,6,350); X,Z=np.meshgrid(x,z)
signal=np.zeros_like(X)
for k in range(9):
    phase=Z-(.45+k*.48)-.32*np.tanh((X-5)/.18)*(X>5)
    signal+=np.sin(phase*18)*np.exp(-((phase)/.08)**2)
signal+=.25*np.random.default_rng(7).normal(size=signal.shape)
ax.imshow(signal,cmap="gray",aspect="auto",extent=[0,10,6,0],vmin=-1.5,vmax=1.5)
ax.plot([5,5.4],[.2,5.8],color="yellow",lw=2)
ax.text(5.5,.4,"Fault",color="yellow")
ax.set_xlabel("Distance (km)"); ax.set_ylabel("Two-way time (s)")
finish(fig,"V1_10_synthetic_seismic_fault")

fig, axs=plt.subplots(1,3,figsize=(11,5),sharey=True)
depth=np.linspace(1000,2200,240)
for i,ax in enumerate(axs):
    gr=45+18*np.sin(depth/85+i*.4)+np.where((depth>1450)&(depth<1620),45,0)+np.random.default_rng(i).normal(0,4,len(depth))
    ax.plot(gr,depth,lw=1); ax.set_xlim(0,150); ax.grid(alpha=.2); ax.set_xlabel(["GR (API)","Vshale (fraction)","Lithology"][i])
    if i==1:
        v=np.clip((gr-30)/(120-30),0,1); ax.plot(v*150,depth,color="crimson",lw=1)
    if i==2:
        for y in [1100,1300,1450,1620,1850,2050]: ax.axhline(y,color="0.5",lw=.6)
        ax.set_xticks([])
axs[0].invert_yaxis(); axs[0].set_ylabel("Depth (m)")
fig.suptitle("Well-log interpretation panel: GR, Vshale and lithology (synthetic)")
finish(fig,"V1_11_gamma_ray_vshale_logs")

fig, ax=plt.subplots(figsize=(10,6))
ax.set_title("Field-photo plate: fault scarp, rupture offset and exposed fault-zone material")
ax.axis("off")
ax.text(.5,.55,"See adjacent credited USGS field photographs in this volume:\n(1) fault scarp; (2) surface rupture offset; (3) trench exposure / colluvium.\nPhotographs document field appearance; they do not calibrate subsurface seal capacity.",ha="center",va="center",fontsize=12,transform=ax.transAxes)
finish(fig,"V1_12_field_photo_guide")

# VOLUME 2: well-log calibration, Allan/juxtaposition, 2D/3D and uncertainty
fig, axs=plt.subplots(1,3,figsize=(11,5),sharey=True)
d=np.linspace(1000,2200,240)
for i,ax in enumerate(axs):
    gr=35+20*np.sin(d/90+i*.25)+np.where((d>1420)&(d<1600),55,0)+np.random.default_rng(12+i).normal(0,3,len(d))
    ax.plot(gr,d); ax.set_xlim(0,140); ax.grid(alpha=.2)
    ax.set_title(["GR input","Vshale transform","QC / cutoff"][i])
    ax.set_xlabel("API / fraction")
    if i==1: ax.plot(np.clip((gr-25)/100,0,1)*140,d,color="crimson")
    if i==2:
        ax.axvline(0,color="0.3"); ax.text(65,1100,"GRmin / GRmax\ncheck",ha="center")
axs[0].invert_yaxis(); axs[0].set_ylabel("Depth (m)")
fig.suptitle("Gamma Ray normalization and Vshale calibration workflow (synthetic)")
finish(fig,"V2_01_GR_Vshale_calibration")

fig, axs=plt.subplots(1,2,figsize=(11,5),sharey=True)
depth=np.linspace(1000,2200,300)
for i,ax in enumerate(axs):
    gr=40+12*np.sin(depth/80)+np.where((depth>1500+i*70)&(depth<1690+i*70),50,0)
    ax.plot(gr,depth,color="darkgreen"); ax.set_xlim(0,130); ax.grid(alpha=.2); ax.set_title("Well A" if i==0 else "Well B")
    ax.set_xlabel("Gamma Ray (API)")
    for y in [1120,1300,1480,1690,1900,2100]: ax.axhline(y,color="0.7",lw=.6)
axs[0].invert_yaxis(); axs[0].set_ylabel("Measured depth (m)")
axs[0].axhspan(1480,1690,color="orange",alpha=.12); axs[1].axhspan(1550,1760,color="orange",alpha=.12)
fig.suptitle("Two-well correlation across a fault: correlation uncertainty must be tracked")
finish(fig,"V2_02_two_well_fault_correlation")

fig, ax=plt.subplots(figsize=(9,5))
ax.set_title("Depth matching and log QC before cross-fault comparison")
z=np.linspace(0,100,300); a=np.sin(z/8)+.15*np.sin(z/2); b=np.sin((z-3)/8)+.15*np.sin((z-3)/2)
ax.plot(a,z,label="Well A raw"); ax.plot(b,z,label="Well B raw",alpha=.7)
ax.plot(b,z+3,label="Well B shifted (example)",ls="--")
ax.invert_yaxis(); ax.set_xlabel("Normalized log response"); ax.set_ylabel("Relative depth"); ax.grid(alpha=.2); ax.legend()
finish(fig,"V2_03_depth_match_QC")

fig, axs=plt.subplots(1,2,figsize=(10,5))
for ax,title,vals in [(axs[0],"Footwall stratigraphic column",[.2,.6,.1,.7,.25,.5]),(axs[1],"Hanging-wall column after throw",[.6,.1,.7,.25,.5,.2])]:
    ax.set_title(title); ax.set_xlim(0,1); ax.set_ylim(0,6); ax.set_xticks([]); ax.set_yticks(range(7))
    for j,v in enumerate(vals):
        ax.add_patch(Rectangle((0,j),1,1,fc=("#e6c27a" if v>.45 else "#8b9ba8"),ec="white"))
        ax.text(.5,j+.5,"Sand" if v>.45 else "Shale",ha="center",va="center",fontsize=8)
fig.suptitle("Illustrative stratigraphic inputs to SGR: use depth-consistent Vshale and throw")
finish(fig,"V2_04_SGR_stratigraphic_inputs")

fig, ax=plt.subplots(figsize=(9,5))
ax.set_title("SGR calculation concept: shale thickness in faulted interval / throw window")
z=np.arange(0,100,1); v=np.clip(.25+.25*np.sin(z/9)+.1*np.cos(z/3),0,1)
ax.fill_betweenx(z,0,v,color="#8da0ae",alpha=.8,label="Vshale(z)")
ax.plot(v,z,color="navy"); ax.invert_yaxis(); ax.set_xlim(0,1); ax.set_xlabel("Vshale (fraction)"); ax.set_ylabel("Stratigraphic depth index")
ax.axhspan(20,75,color="orange",alpha=.15,label="Fault throw integration window")
ax.legend()
finish(fig,"V2_05_SGR_integration_window")

fig, ax=plt.subplots(figsize=(10,5))
ax.set_title("2D Allan / juxtaposition diagram: stratigraphic contacts along fault")
ax.set_xlim(0,10); ax.set_ylim(0,6); ax.set_xlabel("Distance along fault"); ax.set_ylabel("Stratigraphic level")
for x0,x1,y0,y1,c in [(0,3,0,6,"#d9b36c"),(3,6,0,6,"#91a7b5"),(6,10,0,6,"#d9b36c")]:
    ax.add_patch(Rectangle((x0,y0),x1-x0,y1-y0,fc=c,alpha=.15,ec="none"))
for y in [1,2,3,4,5]: ax.plot([0,10],[y,y],color="0.5",lw=.7)
ax.plot([0,10],[1,4.5],color="crimson",lw=2)
ax.fill_between([0,10],[1,4.5],[0,3.5],color="#d9b36c",alpha=.25)
ax.text(1,5.4,"Sand / shale cutoffs"); ax.text(6.7,2.5,"Contact domain")
finish(fig,"V2_06_Allan_2D")

fig=plt.figure(figsize=(9,6)); ax=fig.add_subplot(111,projection="3d")
ax.set_title("3D fault surface with stratigraphic cutoff patches (conceptual)")
u=np.linspace(0,1,18); v=np.linspace(0,1,14); U,V=np.meshgrid(u,v)
X=U*10; Y=V*7; Z=2+2*U+0.7*np.sin(V*3)
ax.plot_surface(X,Y,Z,alpha=.65,cmap="viridis",edgecolor="k",linewidth=.15)
ax.set_xlabel("X (km)"); ax.set_ylabel("Y (km)"); ax.set_zlabel("Depth (relative)")
finish(fig,"V2_07_Allan_3D_fault_surface")

fig=plt.figure(figsize=(9,6)); ax=fig.add_subplot(111,projection="3d")
ax.set_title("3D fault model: horizon offsets and gridded fault segments (synthetic)")
for z0 in [1,2,3,4]:
    xx,yy=np.meshgrid(np.linspace(0,8,10),np.linspace(0,6,8))
    zz=z0+0.18*xx+0.12*yy
    ax.plot_surface(xx,yy,zz,alpha=.25,edgecolor="0.4",linewidth=.2)
yy,zz=np.meshgrid(np.linspace(0,6,12),np.linspace(1,5,10)); xx=4+.15*yy
ax.plot_surface(xx,yy,zz,color="crimson",alpha=.7)
ax.set_xlabel("X"); ax.set_ylabel("Y"); ax.set_zlabel("Depth")
finish(fig,"V2_08_3D_fault_grid")

fig, axs=plt.subplots(2,2,figsize=(10,6))
for ax,title,top,bottom in [(axs[0,0],"Sand–sand", "Sand","Sand"),(axs[0,1],"Sand–shale","Sand","Shale"),(axs[1,0],"Shale–sand","Shale","Sand"),(axs[1,1],"Shale–shale","Shale","Shale")]:
    ax.set_title(title); ax.set_xlim(0,4); ax.set_ylim(0,4); ax.axis("off")
    ax.add_patch(Rectangle((.3,.4),1.4,3,fc="#d9b36c" if top=="Sand" else "#8da0ae",ec="0.3"))
    ax.add_patch(Rectangle((2.3,.4),1.4,3,fc="#d9b36c" if bottom=="Sand" else "#8da0ae",ec="0.3"))
    ax.plot([2,2],[.4,3.4],color="crimson",lw=2)
    ax.text(1,2,top,ha="center"); ax.text(3,2,bottom,ha="center")
    ax.text(2,.1,"Fault",ha="center",fontsize=7)
finish(fig,"V2_09_juxtaposition_examples")

fig, ax=plt.subplots(figsize=(9,5))
ax.set_title("Fault throw distribution along strike and down dip (illustrative)")
x=np.linspace(0,10,40); y=np.linspace(0,6,25); X,Y=np.meshgrid(x,y)
T=25*np.sin(np.pi*X/10)*np.exp(-((Y-3)/3)**2)
c=ax.contourf(X,Y,T,levels=14,cmap="viridis"); fig.colorbar(c,ax=ax,label="Throw (m)")
ax.set_xlabel("Along-strike distance (km)"); ax.set_ylabel("Down-dip coordinate")
finish(fig,"V2_10_fault_throw_distribution")

fig, ax=plt.subplots(figsize=(8,5))
ax.set_title("Fault-seal calibration: SGR vs buoyancy pressure (synthetic points)")
rng=np.random.default_rng(4); sgr=np.linspace(10,90,35); p=0.15+0.018*sgr+rng.normal(0,.18,len(sgr))
ax.scatter(sgr,p,label="Illustrative calibration points"); ax.plot(sgr,.15+.018*sgr,label="Illustrative trend")
ax.set_xlabel("SGR (%)"); ax.set_ylabel("Buoyancy pressure / calibrated capacity (MPa)")
ax.grid(alpha=.2); ax.legend()
ax.text(.02,.02,"Synthetic demonstration only — replace with basin-specific pressure data",transform=ax.transAxes,fontsize=8)
finish(fig,"V2_11_SGR_pressure_calibration")

fig, ax=plt.subplots(figsize=(8,5))
ax.set_title("Capillary entry pressure comparison: fault rock vs host rock (conceptual)")
s=np.linspace(.05,.95,100)
ax.plot(s,2.0*(1-s)**1.8,label="Fault rock")
ax.plot(s,.8*(1-s)**1.4,label="Host reservoir rock")
ax.set_xlabel("Non-wetting phase saturation (fraction)"); ax.set_ylabel("Capillary pressure (MPa)")
ax.grid(alpha=.2); ax.legend()
finish(fig,"V2_12_capillary_entry_comparison")

fig, axs=plt.subplots(2,2,figsize=(10,7))
rng=np.random.default_rng(8); n=12000
pe=rng.lognormal(np.log(1.5),.35,n); pb=rng.normal(1.1,.25,n)
seal=pe>pb
axs[0,0].hist(pe,bins=45,alpha=.8); axs[0,0].set_title("Entry pressure samples"); axs[0,0].set_xlabel("Pe (MPa)")
axs[0,1].hist(pb,bins=45,alpha=.8); axs[0,1].set_title("Buoyancy pressure samples"); axs[0,1].set_xlabel("Pb (MPa)")
axs[1,0].hist(pe-pb,bins=50,alpha=.8); axs[1,0].axvline(0,color="crimson"); axs[1,0].set_title("Margin Pe − Pb")
axs[1,1].bar(["Seal","Leak"],[seal.mean(),1-seal.mean()]); axs[1,1].set_ylim(0,1); axs[1,1].set_title("Estimated frequency (toy model)")
fig.suptitle("Monte Carlo workflow: synthetic distributions only, not a field prediction")
finish(fig,"V2_13_monte_carlo_inputs_outputs")

fig, ax=plt.subplots(figsize=(8,5))
ax.set_title("Sensitivity ranking (illustrative tornado-style standardized effects)")
names=["Entry pressure","SGR","Fault throw","Fluid density","Stress state"]
vals=np.array([.82,.64,.41,.25,.18])
ax.barh(names[::-1],vals[::-1]); ax.set_xlim(0,1); ax.set_xlabel("Illustrative absolute sensitivity")
finish(fig,"V2_14_fault_seal_sensitivity")

fig, ax=plt.subplots(figsize=(8,5))
ax.set_title("Spatial uncertainty on a fault surface: example coefficient of variation")
x=np.linspace(0,10,30); y=np.linspace(0,6,20); X,Y=np.meshgrid(x,y)
cv=.15+.55*np.exp(-((X-5)**2/5+(Y-3)**2/2))+.1*np.sin(X)
c=ax.contourf(X,Y,cv,levels=12,cmap="magma"); fig.colorbar(c,ax=ax,label="Coefficient of variation")
ax.set_xlabel("Along-strike distance (km)"); ax.set_ylabel("Down-dip coordinate")
finish(fig,"V2_15_fault_surface_uncertainty_map")

fig, axs=plt.subplots(1,2,figsize=(10,4.5))
rng=np.random.default_rng(3); a=rng.normal(45,12,1000); b=rng.normal(60,15,1000)
for vals,label in [(a,"Scenario A"),(b,"Scenario B")]:
    axs[0].hist(vals,bins=30,density=True,alpha=.45,label=label)
    s=np.sort(vals); axs[1].plot(s,np.linspace(0,1,len(s)),label=label)
axs[0].set_title("SGR distribution comparison"); axs[0].set_xlabel("SGR (%)")
axs[1].set_title("Empirical cumulative distribution"); axs[1].set_xlabel("SGR (%)"); axs[1].set_ylabel("CDF")
for ax in axs: ax.grid(alpha=.2); ax.legend()
finish(fig,"V2_16_SGR_scenario_comparison")

print("Generated 28 original educational figures in", OUT)
