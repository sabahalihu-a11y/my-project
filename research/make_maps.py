# -*- coding: utf-8 -*-
import json, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon as MplPolygon, Rectangle
from matplotlib.ticker import FuncFormatter
from pyproj import Transformer, Geod
from shapely.geometry import Polygon as ShapelyPolygon

BASE=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
gj=json.load(open(os.path.join(BASE,"data/osm_university_of_dohuk_way514544364.geojson")))
coords=gj["features"][0]["geometry"]["coordinates"][0]
poly_utm_ll=ShapelyPolygon(coords)
tr=Transformer.from_crs("EPSG:4326","EPSG:32638",always_xy=True)
utm=[tr.transform(lon,lat) for lon,lat in coords]
poly_utm=ShapelyPolygon(utm); minE,minN,maxE,maxN=poly_utm.bounds
centre_lon,centre_lat=42.9206246,36.8632502
pres_lon,pres_lat=42.9873392,36.8617770
city_lon,city_lat=42.9924528,36.8542598
plus_lon,plus_lat=42.926671875,36.8572875
auk_lon,auk_lat=42.8648078,36.8648457
plt.rcParams.update({"font.family":"DejaVu Sans"})

# Map1
fig,ax=plt.subplots(figsize=(9.5,10))
xs=[p[0] for p in utm]; ys=[p[1] for p in utm]
ax.add_patch(MplPolygon(utm,closed=True,facecolor="#fde68a",edgecolor="#92400e",lw=2.2,alpha=0.85,zorder=3))
ax.plot(xs,ys,color="#92400e",lw=2.2,zorder=4)
ax.scatter(xs[:-1],ys[:-1],s=18,color="#92400e",zorder=5,edgecolors="white",linewidths=0.5)
ece,nce=tr.transform(centre_lon,centre_lat)
ax.scatter([ece],[nce],marker="*",s=280,color="#b91c1c",edgecolors="white",zorder=6)
ax.annotate("OSM centre\n36.8633N 42.9206E",xy=(ece,nce),xytext=(ece+450,nce+300),fontsize=9,
            arrowprops=dict(arrowstyle="->",color="#b91c1c"),bbox=dict(boxstyle="round,pad=0.3",fc="white",ec="#b91c1c",alpha=0.95))
pe,pn=tr.transform(plus_lon,plus_lat)
ax.scatter([pe],[pn],marker="X",s=120,color="#1d4ed8",edgecolors="white",zorder=6)
ax.annotate("Convention Center plus-code\n8H84VW4G+WM7\n36.8573N 42.9267E",xy=(pe,pn),xytext=(pe+500,pn-750),fontsize=9,
            arrowprops=dict(arrowstyle="->",color="#1d4ed8"),bbox=dict(boxstyle="round,pad=0.3",fc="white",ec="#1d4ed8",alpha=0.95))
ax.add_patch(Rectangle((minE,minN),maxE-minE,maxN-minN,fill=False,edgecolor="#374151",lw=1.2,ls="--",zorder=2))
ax.set_xlim(minE-600,maxE+650); ax.set_ylim(minN-650,maxN+700)
ax.xaxis.set_major_formatter(FuncFormatter(lambda x,pos: f"{x:,.0f}"))
ax.yaxis.set_major_formatter(FuncFormatter(lambda x,pos: f"{x:,.0f}"))
for lbl in ax.get_xticklabels()+ax.get_yticklabels(): lbl.set_fontsize(8)
ax.set_xlabel("UTM Zone 38N — Easting (m)  [EPSG:32638]"); ax.set_ylabel("UTM Zone 38N — Northing (m)")
ax.set_title("University of Duhok — Malta Campus (OSM way 514544364)\n3,499,182 m2 = 349.92 ha = 3.499 km2 = 1,399.7 Iraqi dunams",fontsize=13,weight="bold",pad=14)
ax.grid(True,alpha=0.3); ax.set_aspect("equal")
ax.annotate("",xy=(maxE+350,maxN+450),xytext=(maxE+350,maxN+120),arrowprops=dict(arrowstyle="-|>",lw=2,color="black"))
ax.text(maxE+350,maxN+560,"N",fontsize=15,weight="bold",ha="center")
sx=minE+100; sy=minN-450
ax.plot([sx,sx+1000],[sy,sy],color="black",lw=4,solid_capstyle="butt")
ax.text(sx+500,sy+120,"1,000 m",ha="center",fontsize=10,bbox=dict(boxstyle="round,pad=0.2",fc="white",ec="black",alpha=0.95))
fig.text(0.5,0.02,"Dashed = bounding box 1,912 x 2,950 m (5.64 km2) — NOT campus area. Solid = OSM polygon used. 31 distinct vertices (+ closing point).",ha="center",fontsize=9,style="italic")
fig.tight_layout(rect=[0,0.04,1,1]); fig.savefig(os.path.join(BASE,"maps/map1_malta_polygon_utm38n.png"),dpi=220); plt.close(fig)

# Map2 locator
fig,ax=plt.subplots(figsize=(11,6.8))
xsll=[c[0] for c in coords]; ysll=[c[1] for c in coords]
ax.add_patch(MplPolygon(coords,closed=True,facecolor="#fde68a",edgecolor="#92400e",lw=2,alpha=0.9,zorder=4))
ax.plot(xsll,ysll,color="#92400e",lw=2,zorder=5)
ax.scatter([centre_lon],[centre_lat],marker="*",s=240,color="#b91c1c",edgecolors="white",zorder=6)
ax.scatter([pres_lon],[pres_lat],marker="s",s=130,color="#065f46",edgecolors="white",zorder=6)
ax.scatter([city_lon],[city_lat],marker="o",s=80,color="black",zorder=6)
ax.scatter([auk_lon],[auk_lat],marker="^",s=120,color="#6b7280",edgecolors="white",zorder=6)
geod=Geod(ellps="WGS84"); _,_,dist=geod.inv(centre_lon,centre_lat,pres_lon,pres_lat)
ax.plot([centre_lon,pres_lon],[centre_lat,pres_lat],color="#374151",lw=1.2,ls=":",zorder=3)
ax.annotate("MALTA CAMPUS (main / western)\nOSM polygon = 349.92 ha",xy=(centre_lon,centre_lat),xytext=(42.865,36.880),
            fontsize=10,weight="bold",arrowprops=dict(arrowstyle="->",color="#b91c1c"),
            bbox=dict(boxstyle="round,pad=0.35",fc="white",ec="#92400e",alpha=0.98))
ax.annotate("DUHOK-CENTER / PRESIDENCY point\n(node only, no polygon)\n36.8618N 42.9873E",xy=(pres_lon,pres_lat),xytext=(42.962,36.878),
            fontsize=9,arrowprops=dict(arrowstyle="->",color="#065f46"),
            bbox=dict(boxstyle="round,pad=0.35",fc="white",ec="#065f46",alpha=0.98))
ax.text((centre_lon+pres_lon)/2,(centre_lat+pres_lat)/2+0.005,f"{dist:,.0f} m centre-to-Presidency",fontsize=9,ha="center",
        bbox=dict(boxstyle="round,pad=0.25",fc="white",ec="#374151",alpha=0.95))
ax.annotate("Duhok city centre (OSM node)",xy=(city_lon,city_lat),xytext=(42.972,36.836),fontsize=9,arrowprops=dict(arrowstyle="->",color="black"))
ax.annotate("American Univ. of Kurdistan\n(neighbour — EXCLUDED)",xy=(auk_lon,auk_lat),xytext=(42.812,36.840),fontsize=9,color="#374151",
            arrowprops=dict(arrowstyle="->",color="#6b7280"))
ax.annotate("",xy=(42.802,36.864),xytext=(42.838,36.864),arrowprops=dict(arrowstyle="-|>",lw=2,color="#166534"))
ax.text(42.800,36.872,"Agricultural research land: '15 km west of Duhok'\n(UoD AES page) — direction only, no boundary published",fontsize=9,color="#166534",
        bbox=dict(boxstyle="round,pad=0.3",fc="white",ec="#166534",alpha=0.95))
ax.set_xlim(42.79,43.04); ax.set_ylim(36.822,36.898)
ax.set_xlabel("Longitude (deg E)"); ax.set_ylabel("Latitude (deg N)")
ax.set_title("Locator: Malta polygon vs Duhok-center point and neighbouring university",fontsize=13,weight="bold",pad=12)
ax.grid(True,alpha=0.3)
fig.tight_layout(); fig.savefig(os.path.join(BASE,"maps/map2_locator_two_campuses.png"),dpi=220); plt.close(fig)

# Chart3
labels=["Parking study claim\n2.33 km2 (2020)\nNOT VERIFIED in text","Earlier geoid study [21]\n~2.9 km2 same campus","TU Dortmund diss. claim\n311 ha = 3.11 km2\nNOT VERIFIED in text","OSM Malta polygon\n(geodesic, this study)","Geoid 1st model\n'campus boundary only'\n3.6 km2 (2021)","Geoid test area (rectangle)\n6.5 km2 = 3.2 x 2 km (2021)\n2nd model = 6.6 km2"]
values=[233,290,311,349.92,360,650]
colors=["#fca5a5","#93c5fd","#fca5a5","#92400e","#2563eb","#9ca3af"]
hatches=["///","","///","","",".."]
fig,ax=plt.subplots(figsize=(11.5,5.6))
bars=ax.barh(labels[::-1],values[::-1],color=colors[::-1],edgecolor="black",height=0.62)
for b,v,h in zip(bars,values[::-1],hatches[::-1]):
    if h: b.set_hatch(h)
    ax.text(v+12,b.get_y()+b.get_height()/2,f"{v:.1f} ha",va="center",fontsize=10,weight="bold")
ax.set_xlim(0,770); ax.set_xlabel("Area (hectares) — 1 ha = 10,000 m2 ; 1 Iraqi dunam = 2,500 m2")
ax.set_title("All Malta-campus area figures compared\nHatched red = attributed claim, passage NOT retrieved (NOT OFFICIALLY VERIFIED)",fontsize=13,weight="bold",pad=12)
ax.grid(axis="x",alpha=0.3)
fig.tight_layout(); fig.savefig(os.path.join(BASE,"maps/chart3_all_area_figures_ha.png"),dpi=220); plt.close(fig)
print("maps v2 done")
