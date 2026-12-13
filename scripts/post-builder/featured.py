import sys; sys.path.insert(0,'.')
from design import *
from PIL import Image
P2=B+'/linkedin/featured'
def col(title,items,dark=False):
    li=''.join(f'<div style="display:flex;gap:14px;align-items:baseline;margin-top:12px"><span style="width:8px;height:8px;border-radius:50%;flex:none;background:{"#C9A27A" if dark else "#7A4A2E"};transform:translateY(-4px)"></span><span>{t}</span></div>' for t in items)
    return f'<div style="padding:28px 30px 30px;border-radius:28px;{"background:var(--esp);color:var(--biscuit)" if dark else "background:var(--raised);border:1.5px solid var(--line)"}"><h3 style="font-size:36px">{title}</h3><div style="font-size:22px;line-height:1.3;margin-top:4px;{"color:#E8D9C6" if dark else ""}">{li}</div></div>'
aud=[('Professional brands','Coaches and consultants'),('Online stores','Shopify and Amazon sellers'),('Local businesses','Salons, clinics, shops')]
audh=''.join(f'<div style="flex:1;padding:16px 4px 0;border-top:2px solid var(--milk)"><div class="serif" style="font-size:28px">{a}</div><div style="font-size:21px;color:var(--milk);margin-top:6px">{b}</div></div>' for a,b in aud)
tools=' · '.join(['Meta Ads','Canva','Klaviyo','Mailchimp','Make.com','Zapier','Shopify','AI agents'])
body=f'''<div class="c" style="display:flex;flex-direction:column;padding:66px 80px 56px">
<div style="display:flex;justify-content:space-between;align-items:flex-start">
 <div style="width:560px">
  {brand()}
  <p style="font-size:26px;color:var(--milk);font-weight:600;margin-top:46px">Hi, I'm Kaothar.</p>
  <h1 style="font-size:58px;margin-top:12px">Marketing that gets you noticed. AI that does the busywork.</h1>
  <p style="font-size:24px;line-height:1.4;color:var(--milk);margin-top:20px">Social media marketing and AI automation. 70+ businesses since 2022.</p>
 </div>
 <div style="position:relative;width:320px;height:320px;margin-top:40px;flex:none">
  <img src="file://{A}/kaothar-black-blazer.jpg" style="position:absolute;inset:7%;width:86%;height:86%;border-radius:50%;object-fit:cover;object-position:50% 22%">{ring('#7A4A2E')}</div>
</div>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:40px">
 {col('Get noticed',['A brand look people recognise','Content plans that lead to sales','Posts, carousels and short videos','Meta ads aimed at buyers','Email that keeps selling'])}
 {col('Do less by hand',['Every lead answered in minutes','DM and email replies, automated','One idea, a week of posts','Clients onboarded on their own','Make.com, Zapier and AI agents'],True)}
</div>
<p style="font-size:22px;font-weight:600;color:var(--milk);margin-top:36px">Who I work with</p>
<div style="display:flex;gap:20px;margin-top:10px">{audh}</div>
<p style="font-size:19px;line-height:1.45;color:var(--milk);margin-top:18px">Fashion, beauty, healthcare, digital products and more.<br>Tools: {tools}</p>
<div style="display:flex;margin-top:auto;border-top:1.5px solid var(--line);border-bottom:1.5px solid var(--line)"><div style="flex:1;padding:22px 0;"><div class="serif" style="font-size:46px">70+</div><div style="font-size:20px;color:var(--milk);margin-top:4px">businesses helped</div></div><div style="flex:1;padding:22px 0;border-left:1.5px solid var(--line);padding-left:28px"><div class="serif" style="font-size:46px">Since 2022</div><div style="font-size:20px;color:var(--milk);margin-top:4px">marketing and automation</div></div><div style="flex:1;padding:22px 0;border-left:1.5px solid var(--line);padding-left:28px"><div class="serif" style="font-size:46px">24/7</div><div style="font-size:20px;color:var(--milk);margin-top:4px">lead follow-up</div></div></div>
<div style="margin-top:34px;display:flex;align-items:center;justify-content:space-between">
 <span style="background:var(--zest);color:var(--esp);font-weight:700;font-size:26px;padding:16px 34px;border-radius:999px">Book a call</span>
 <span style="font-size:24px;font-weight:600">kaotharoladosu.vercel.app</span>
</div></div>'''
hp=P2+'/featured-about-kaothar.html'; open(hp,'w').write(page(body))
big=P2+'/featured-about-kaothar-2160x2700.png'; shot(hp,big)
Image.open(big).convert('RGB').resize((1080,1350),Image.LANCZOS).save(P2+'/featured-about-kaothar-1080x1350.png')
print('ok')
