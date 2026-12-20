"""Veteran story graphic template. python3 vet_template.py <out.jpg>
Edit CONFIG below per Veteran."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import sys, os
REPO=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAL={ # branch: (background, accent)
 "Army":(( 18, 18, 18),(255,204,  1)),   # black & gold
 "Navy":((  0, 32, 91),(255,199, 44)),   # navy blue & gold
 "AirForce":((  0, 38,105),(198,204,214)),# Air Force blue & silver
 "MarineCorps":((120, 12, 18),(255,199, 44)), # deep scarlet & gold
 "CoastGuard":((  0, 45,114),(255,255,255)),  # CG blue & white
 "SpaceForce":(( 12, 16, 28),(198,204,214)),  # black & silver
}
SEAL={"Army":"Army_Seal","Navy":"Navy_Seal","AirForce":"AirForce_Seal","MarineCorps":"MarineCorps_Seal","CoastGuard":"CoastGuard_Seal","SpaceForce":"SpaceForce_Seal"}
CONFIG=dict(branch="Army",photo="media/archive/Veterans/VernonBaker_Portrait.jpg",
 ribbon="media/archive/Logos/MedalOfHonor_Ribbon.png",
 name="Vernon J. Baker",line2="Medal of Honor, World War II",line3="Born in Cheyenne, December 17, 1919")
F="/usr/share/fonts/truetype/google-fonts/Poppins-%s.ttf"
f=lambda w,s: ImageFont.truetype(F%w,s)
def build(c,out):
    bg,ac=PAL[c["branch"]]; white=(255,255,255)
    W,H=1080,1350
    im=Image.new("RGB",(W,H),bg); d=ImageDraw.Draw(im)
    d.rectangle([50,50,W-51,H-51],outline=ac,width=4)
    p=Image.open(c["photo"]).convert("RGB")
    pw=640; ph=round(p.height*pw/p.width)
    if ph>830: ph=830; pw=round(p.width*ph/p.height)
    p=p.resize((pw,ph),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.2,60,2))
    x=(W-pw)//2; y=110
    d.rectangle([x-6,y-6,x+pw+5,y+ph+5],fill=ac); im.paste(p,(x,y))
    top=y+ph+45; ls=200
    lg=Image.open(f"{REPO}/archive/Logos/{SEAL[c['branch']]}.png").convert("RGBA").resize((ls,ls),Image.LANCZOS)
    lx=115; im.paste(lg,(lx,top),lg)
    tx=lx+ls+35; ty=top+8
    d.text((tx,ty),c["name"],font=f("Bold",58),fill=white)
    d.text((tx,ty+82),c["line2"],font=f("Medium",34),fill=ac)
    d.text((tx,ty+130),c["line3"],font=f("Regular",33),fill=white)
    t="Wyoming Veterans Memorial Park"; fn=f("Regular",38)
    w=d.textlength(t,font=fn); d.text(((W-w)/2,1222),t,font=fn,fill=ac)
    if c.get("ribbon"):
        rb=Image.open(c["ribbon"]).convert("RGB")
        rw=400; rh=round(rb.height*rw/rb.width); rb=rb.resize((rw,rh),Image.LANCZOS)
        rx=(W-rw)//2; ry=28
        sh=Image.new("L",(W,H),0); ImageDraw.Draw(sh).rectangle([rx+2,ry+6,rx+rw+9,ry+rh+13],fill=170)
        sh=sh.filter(ImageFilter.GaussianBlur(9)); im.paste(Image.new("RGB",(W,H),(0,0,0)),(0,0),sh)
        d=ImageDraw.Draw(im); d.rectangle([rx-4,ry-4,rx+rw+3,ry+rh+3],fill=ac); im.paste(rb,(rx,ry))
    im.save(out,quality=90)
if __name__=="__main__": build(CONFIG,sys.argv[1])
