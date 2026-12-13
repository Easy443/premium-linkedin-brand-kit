import sys; sys.path.insert(0,'.')
from design import *
from PIL import Image
P2=B+'/linkedin/featured'
W,H=1200,628
def li(items,dark):
    c="#C9A27A" if dark else "#7A4A2E"
    return ''.join(f'<div style="display:flex;gap:10px;align-items:baseline;margin-top:7px"><span style="width:6px;height:6px;border-radius:50%;flex:none;background:{c};transform:translateY(-3px)"></span><span>{t}</span></div>' for t in items)
body=f'''<div class="c" style="width:{W}px;height:{H}px;display:flex">
<div style="width:560px;padding:44px 0 40px 56px;display:flex;flex-direction:column">
 {brand()}
 <div style="display:flex;align-items:center;gap:26px;margin-top:30px">
  <div style="position:relative;width:200px;height:200px;flex:none">
   <img src="file://{A}/kaothar-black-blazer.jpg" style="position:absolute;inset:7%;width:86%;height:86%;border-radius:50%;object-fit:cover;object-position:50% 22%">{ring('#7A4A2E')}</div>
  <div><p style="font-size:20px;color:var(--milk);font-weight:600">Hi, I'm Kaothar.</p>
  <p style="font-size:18px;line-height:1.4;color:var(--milk);margin-top:8px">Social media marketing and AI automation. 70+ businesses since 2022.</p></div>
 </div>
 <h1 style="font-size:44px;margin-top:26px">Marketing that gets you noticed. AI that does the busywork.</h1>
 <div style="margin-top:auto;display:flex;align-items:center;gap:22px">
  <span style="background:var(--zest);color:var(--esp);font-weight:700;font-size:19px;padding:11px 24px;border-radius:999px">Book a call</span>
  <span style="font-size:17px;font-weight:600">kaotharoladosu.vercel.app</span></div>
</div>
<div style="flex:1;padding:40px 48px 36px 10px;display:flex;flex-direction:column;gap:14px">
 <div style="display:grid;grid-template-columns:1fr 1fr;gap:14px">
  <div style="padding:20px 20px 22px;border-radius:20px;background:var(--raised);border:1.5px solid var(--line)"><h3 style="font-size:26px">Get noticed</h3><div style="font-size:15.5px;line-height:1.3;margin-top:4px">{li(['A brand look people recognise','Content plans that lead to sales','Posts, carousels and short videos','Meta ads aimed at buyers','Email that keeps selling'],False)}</div></div>
  <div style="padding:20px 20px 22px;border-radius:20px;background:var(--esp);color:var(--biscuit)"><h3 style="font-size:26px">Do less by hand</h3><div style="font-size:15.5px;line-height:1.3;margin-top:4px;color:#E8D9C6">{li(['Every lead answered in minutes','DM and email replies, automated','One idea, a week of posts','Clients onboarded on their own','Make.com, Zapier and AI agents'],True)}</div></div>
 </div>
 <p style="font-size:15px;font-weight:600;color:var(--milk);margin-top:6px">Who I work with</p>
 <div style="display:flex;gap:14px;margin-top:-6px">'''+''.join(f'<div style="flex:1;padding-top:10px;border-top:2px solid var(--milk)"><div class="serif" style="font-size:19px">{a}</div><div style="font-size:14px;color:var(--milk);margin-top:3px">{b}</div></div>' for a,b in [('Professional brands','Coaches and consultants'),('Online stores','Shopify and Amazon sellers'),('Local businesses','Salons, clinics, shops')])+f'''</div>
 <div style="display:flex;margin-top:14px;border-top:1.5px solid var(--line);border-bottom:1.5px solid var(--line)"><div style="flex:1;padding:12px 0;"><div class="serif" style="font-size:28px">70+</div><div style="font-size:13.5px;color:var(--milk);margin-top:2px">businesses helped</div></div><div style="flex:1;padding:12px 0;border-left:1.5px solid var(--line);padding-left:18px"><div class="serif" style="font-size:28px">Since 2022</div><div style="font-size:13.5px;color:var(--milk);margin-top:2px">marketing and automation</div></div><div style="flex:1;padding:12px 0;border-left:1.5px solid var(--line);padding-left:18px"><div class="serif" style="font-size:28px">24/7</div><div style="font-size:13.5px;color:var(--milk);margin-top:2px">lead follow-up</div></div></div>
 <p style="font-size:13.5px;line-height:1.45;color:var(--milk);margin-top:auto">Fashion, beauty, healthcare, digital products and more. Tools: Meta Ads · Canva · Klaviyo · Mailchimp · Make.com · Zapier · Shopify · AI agents</p>
</div></div>'''
hp=P2+'/featured-wide.html'; open(hp,'w').write(page(body))
big=P2+'/featured-wide-2400x1256.png'; shot(hp,big,W,H)
Image.open(big).convert('RGB').resize((1200,628),Image.LANCZOS).save(P2+'/featured-wide-1200x628.png')
print('ok')
