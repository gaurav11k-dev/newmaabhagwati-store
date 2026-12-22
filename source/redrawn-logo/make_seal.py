import math,sys
M,M2,G,GL,GD='#7a1030','#5e0b24','#c89b3c','#e8c872','#9c7426'
o=[]
# laurel
def branch(sign):
    a0,a1=104,252
    pts=[]
    s=f'<path d="'
    R=462
    for k,a in enumerate(range(a0,a1+1,2)):
        t=math.radians(a if sign<0 else 180-a)
        pts.append((500+R*math.cos(t),500+R*math.sin(t)))
    o.append('<path d="M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in pts)+f'" fill="none" stroke="{G}" stroke-width="5" stroke-linecap="round"/>')
    n=len(pts)
    for i in range(2,n-1,3):
        (x,y),(x2,y2)=pts[i],pts[i+1]
        dx,dy=x2-x,y2-y;L=math.hypot(dx,dy);dx/=L;dy/=L
        nx,ny=(x-500)/462,(y-500)/462
        sc=1-0.45*(i/n)
        for side in(1,-1):
            ang=math.degrees(math.atan2(dy*0.75+ny*side*0.66,dx*0.75+nx*side*0.66))
            cx,cy=x+(nx*side*0.66+dx*.75)*20*sc,y+(ny*side*0.66+dy*.75)*20*sc
            o.append(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{27*sc:.1f}" ry="{10*sc:.1f}" transform="rotate({ang:.1f} {cx:.1f} {cy:.1f})" fill="{G if side>0 else GD}"/>')
    x,y=pts[-1];x0,y0=pts[-3];dx,dy=x-x0,y-y0;L=math.hypot(dx,dy);ang=math.degrees(math.atan2(dy,dx))
    o.append(f'<ellipse cx="{x+dx/L*14:.1f}" cy="{y+dy/L*14:.1f}" rx="16" ry="7" transform="rotate({ang:.1f} {x+dx/L*14:.1f} {y+dy/L*14:.1f})" fill="{G}"/>')
branch(-1);branch(1)
o.append(f'<circle cx="500" cy="500" r="418" fill="{M}" stroke="{G}" stroke-width="9"/><circle cx="500" cy="500" r="404" fill="none" stroke="{G}" stroke-width="2"/>')
o.append(f'<circle cx="500" cy="500" r="326" fill="{M2}" stroke="{G}" stroke-width="7"/><circle cx="500" cy="500" r="314" fill="none" stroke="{G}" stroke-width="1.5"/>')
# rays
o.append('<clipPath id="sclip"><circle cx="500" cy="500" r="312"/></clipPath><g clip-path="url(#sclip)" stroke="'+G+'" stroke-width="3" opacity=".28">'+''.join(
 f'<path d="M{500+60*math.cos(math.radians(a)):.1f} {320+60*math.sin(math.radians(a)):.1f}L{500+330*math.cos(math.radians(a)):.1f} {320+330*math.sin(math.radians(a)):.1f}"/>' for a in range(190,351,10))+'</g>')
# text paths
o.append('<path id="stop" d="M148 500A352 352 0 0 1 852 500" fill="none"/><path id="sbot" d="M112 500A388 388 0 0 0 888 500" fill="none"/>')
o.append(f'<text font-family="Cinzel,Georgia,serif" font-weight="700" font-size="56" letter-spacing="3" fill="{GL}"><textPath href="#stop" startOffset="50%" text-anchor="middle">NEW MAA BHAGWATI STORE</textPath></text>')
o.append(f'<text font-family="Cinzel,Georgia,serif" font-weight="700" font-size="44" letter-spacing="8" fill="{GL}"><textPath href="#sbot" startOffset="50%" text-anchor="middle">BIRGUNJ · NEPAL</textPath></text>')
for x in(118,882):o.append(f'<path d="M{x} 486l12 14-12 14-12-14z" fill="{G}"/>')
# torch
T=f'''<path d="M500 236C536 276 556 296 546 330C540 350 522 356 500 356C478 356 460 350 454 330C444 296 464 276 500 236Z" fill="#d9452b"/>
<path d="M500 268C522 294 532 310 526 332C522 344 512 348 500 348C488 348 478 344 474 332C468 310 478 294 500 268Z" fill="#f08a24"/>
<path d="M500 300C512 314 516 324 512 336C510 342 505 344 500 344C495 344 490 342 488 336C484 324 488 314 500 300Z" fill="#ffd36b"/>
<path d="M446 350H554L538 390H462Z" fill="{G}"/><path d="M442 344H558V356H442Z" fill="{GL}"/><path d="M462 382H538V392H462Z" fill="{GD}"/>
<path d="M478 392H522L509 482H491Z" fill="{G}"/><path d="M500 392H522L509 482H500Z" fill="{GD}" opacity=".45"/><path d="M475 412H525V422H475ZM481 448H519V456H481Z" fill="{GL}"/><circle cx="500" cy="486" r="9" fill="{GL}"/>'''
o.append(T)
o.append(f'<text x="500" y="228" text-anchor="middle" font-family="Hind,sans-serif" font-weight="700" font-size="50" fill="{GL}">ॐ</text>')
o.append(f'<text x="500" y="606" text-anchor="middle" font-family="Cinzel,Georgia,serif" font-weight="700" font-size="112" letter-spacing="6" fill="{GL}">NMB</text>')
o.append(f'<path d="M322 639H392M608 639H678" stroke="{G}" stroke-width="2.5"/><text x="500" y="650" text-anchor="middle" font-family="Cinzel,Georgia,serif" font-weight="700" font-size="32" letter-spacing="3" fill="{G}">EST. 2003</text>')
o.append(f'<text x="500" y="702" text-anchor="middle" font-family="Cinzel,Georgia,serif" font-weight="600" font-size="31" fill="{GL}">Readymade Suit &amp; Nighty</text>')
o.append(f'<text x="500" y="752" text-anchor="middle" font-family="Hind,sans-serif" font-weight="600" font-size="28" fill="{G}">ॐ भूर्भुवः स्वः</text>')
seal='\n'.join(o)
mark=f'<circle cx="500" cy="500" r="480" fill="{M}" stroke="{G}" stroke-width="28"/><circle cx="500" cy="500" r="430" fill="none" stroke="{G}" stroke-width="8"/><g transform="translate(500 505) scale(2.55) translate(-500 -364)">{T}</g>'
fonts='<style>@import url("https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700&amp;family=Hind:wght@600;700&amp;display=swap");</style>'
open(sys.argv[1]+'/seal.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000">{fonts}{seal}</svg>')
open(sys.argv[2]+'/seal_sym.txt','w').write(f'<symbol id="seal" viewBox="0 0 1000 1000">{seal}</symbol><symbol id="mark" viewBox="0 0 1000 1000">{mark}</symbol>')
