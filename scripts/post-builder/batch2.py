from design import *
import sys
PH=P+'/_build/photos'; ST=A+'/stock'
ONLY=sys.argv[1:]
def want(k): return not ONLY or k in ONLY
def counter(i,n,dark=False): return f'<p style="position:absolute;right:80px;top:84px;font-size:24px;color:{"var(--caramel)" if dark else "var(--milk)"}">{i} / {n}</p>'
def logo_top(dark=False): return f'<div style="position:absolute;left:80px;top:72px">{brand(dark)}</div>'
def pill(t,dark=False): return f'<div style="display:inline-block;padding:24px 42px;border-radius:999px;background:var(--zest);color:var(--esp);font-size:32px;font-weight:600">{t}</div>'
def build_pdf(folder,slides,pdfname):
    d=f'{P}/{folder}'; os.makedirs(d+'/slides',exist_ok=True); pngs=[]
    for i,b in enumerate(slides,1):
        hp=f'{d}/slides/slide-{i:02d}.html'; open(hp,'w').write(page(b))
        big=f'{d}/slides/slide-{i:02d}.png'; shot(hp,big); pngs.append(big)
    ims=[Image.open(p).convert('RGB') for p in pngs]
    ims[0].save(f'{d}/{pdfname}.pdf',save_all=True,append_images=ims[1:],resolution=200,quality=90)
    n=len(ims); cols=min(n,4); rows=(n+cols-1)//cols
    sheet=Image.new('RGB',(cols*545+5,rows*685+5),'#F3E8DA')
    for i,im in enumerate(ims):
        sheet.paste(im.resize((540,675),Image.LANCZOS),(5+(i%cols)*545,5+(i//cols)*685))
    sheet.save(f'{d}/carousel-preview.jpg',quality=82); print('pdf',folder,n)

# ---------- POST 6: The stranger test (profile wireframe carousel) ----------
def profile(hl=None,scale=1.0):
    on=lambda k:'outline:6px solid #EE8A2A;outline-offset:6px;' if hl==k else ''
    dim=lambda k:'' if (hl is None or hl==k) else 'opacity:.38;'
    return f'''<div style="width:760px;background:#fff;border-radius:34px;overflow:visible;box-shadow:0 2px 0 var(--line);border:2px solid var(--line);transform:scale({scale});transform-origin:top left">
 <div style="height:190px;border-radius:32px 32px 0 0;background:var(--esp);position:relative;{on('banner')}{dim('banner')}">
  <p class="serif" style="position:absolute;left:300px;top:46px;right:36px;font-size:34px;line-height:1.1;color:var(--biscuit)">I help coaches fill their calendar</p>
  <div style="position:absolute;left:300px;top:128px;padding:8px 20px;border-radius:999px;background:var(--zest);color:var(--esp);font-size:18px;font-weight:600">Book a call</div></div>
 <div style="position:absolute;margin:-110px 0 0 40px;width:210px;height:210px;border-radius:50%;border:8px solid #fff;overflow:hidden;{on('photo')}{dim('photo')}"><img src="file://{ST}/pro-brand.jpg" style="width:100%;height:100%;object-fit:cover;object-position:62% 30%"></div>
 <div style="padding:120px 40px 40px">
  <p style="font-size:34px;font-weight:600;{dim('headline') if hl!='headline' else ''}">Amara Bello</p>
  <p style="font-size:25px;line-height:1.35;margin-top:8px;padding:10px 12px;border-radius:12px;{on('headline')}{dim('headline')}">Business coach for new founders | I help you get your first 10 paying clients | Book a free call</p>
  <div style="margin-top:28px;padding:22px;border-radius:20px;background:var(--raised);border:2px solid var(--line);display:flex;gap:18px;align-items:center;{on('featured')}{dim('featured')}">
   <div style="width:110px;height:110px;flex:none;border-radius:14px;background:var(--esp);position:relative"><div style="position:absolute;inset:18px">{ring('#C9A27A',w=5,r=7)}</div></div>
   <div><p style="font-size:18px;color:var(--milk);font-weight:600">Featured</p><p class="serif" style="font-size:28px;line-height:1.15;margin-top:6px">My 3-step plan for your first 10 clients</p></div></div>
 </div></div>'''
S6=[]; N6=7
S6.append(f'''<div class="c">{logo_top()}{counter(1,N6)}
 <h1 style="position:absolute;left:80px;right:80px;top:180px;font-size:104px;line-height:1">The stranger test</h1>
 <p style="position:absolute;left:80px;right:140px;top:310px;font-size:40px;line-height:1.3;color:var(--milk)">Would someone who's never met you know what you do before they scroll away?</p>
 <div style="position:absolute;left:160px;top:520px;transform:rotate(-3deg)">{profile(None,.98)}</div>
 <div style="position:absolute;right:70px;top:520px;width:150px;height:150px">{ring('#7A4A2E',w=2.6,r=4)}<span class="serif" style="position:absolute;inset:0;display:grid;place-items:center;font-size:40px;line-height:1;text-align:center">5<br><span style="font-size:22px;font-family:HG">checks</span></span></div>
 <p style="position:absolute;left:80px;bottom:64px;font-size:28px;font-weight:600">Swipe to run it on your profile</p></div>''')
checks=[
 ('photo','Your photo','Your face fills most of the circle, in good light, looking like someone who would answer a message.','A logo, a group photo, or a picture from across the room.'),
 ('headline','Your headline','Who you help and what changes for them, then one way to start.','Just a job title, or five titles separated by lines.'),
 ('banner','Your banner','One sentence about what you do and one way to reach you, kept clear of your photo.','The default blue background, or a busy quote nobody can read.'),
 ('featured','Your featured post','The one post, result or link you want a new client to see first.','Nothing pinned, so people have to dig for proof.'),
]
for i,(k,t,good,bad) in enumerate(checks):
    S6.append(f'''<div class="c">{logo_top()}{counter(i+2,N6)}
 <div style="position:absolute;left:198px;top:170px">{profile(k,.9)}</div><p style="position:absolute;left:80px;top:178px;font-size:20px;color:var(--milk);writing-mode:vertical-rl;transform:rotate(180deg)">Example profile</p>
 <div style="position:absolute;left:80px;right:80px;top:880px">
  <div style="display:flex;align-items:center;gap:22px"><span class="serif" style="width:78px;height:78px;border-radius:50%;background:var(--zest);display:grid;place-items:center;font-size:40px">{i+1}</span><h2 style="font-size:66px">{t}</h2></div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:24px;margin-top:34px">
   <div style="padding:28px;border-radius:24px;background:var(--esp);color:var(--biscuit)"><p style="font-size:22px;font-weight:600;color:var(--zest)">Passes</p><p style="font-size:28px;line-height:1.35;margin-top:10px">{good}</p></div>
   <div style="padding:28px;border-radius:24px;border:2px dashed var(--caramel)"><p style="font-size:22px;font-weight:600;color:var(--milk)">Fails</p><p style="font-size:28px;line-height:1.35;margin-top:10px;color:var(--milk)">{bad}</p></div>
  </div></div></div>''')
sw=''.join(f'<div style="width:150px;height:150px;border-radius:50%;background:{c};border:3px solid #C9A27A;"></div>' for c in ['#26160F','#7A4A2E','#EE8A2A','#C9A27A','#F3E8DA'])
S6.append(f'''<div class="c dark">{logo_top(True)}{counter(6,N6,True)}
 <div style="display:flex;align-items:center;gap:22px;position:absolute;left:80px;top:200px"><span class="serif" style="width:78px;height:78px;border-radius:50%;background:var(--zest);color:var(--esp);display:grid;place-items:center;font-size:40px">5</span><h2 style="font-size:66px">Your look</h2></div>
 <p style="position:absolute;left:80px;right:80px;top:330px;font-size:40px;line-height:1.35;color:var(--caramel)">The same colours, fonts and style on every post, so people know it's you before they read your name.</p>
 <div style="position:absolute;left:80px;right:80px;top:600px;display:flex;justify-content:space-between">{sw}</div>
 <div style="position:absolute;left:80px;right:80px;top:820px;display:grid;grid-template-columns:1fr 1fr 1fr;gap:20px">
  {''.join(f'<div style="height:300px;border-radius:22px;background:{bg};position:relative;overflow:hidden"><p class="serif" style="position:absolute;left:24px;right:24px;top:28px;font-size:34px;line-height:1.1;color:{fg}">{tx}</p><span style="position:absolute;left:24px;bottom:24px;width:22px;height:22px;border-radius:50%;background:#EE8A2A"></span></div>' for bg,fg,tx in [('#F3E8DA','#26160F','Post one'),('#341F16','#F3E8DA','Post two'),('#FBF6EF','#26160F','Post three')])}
 </div>
 <p style="position:absolute;left:80px;bottom:64px;font-size:26px;color:var(--caramel)">Pick 2 fonts and up to 5 colours. Then stop changing them.</p></div>''')
S6.append(f'''<div class="c">{counter(7,N6)}
 <div style="position:absolute;left:80px;top:150px;width:360px;height:360px">
  <img src="file://{A}/kaothar-black-blazer.jpg" style="position:absolute;inset:7%;width:86%;height:86%;border-radius:50%;object-fit:cover;object-position:50% 25%">{ring('#7A4A2E')}</div>
 <h2 style="position:absolute;left:80px;right:80px;top:580px;font-size:92px">Failed one? Fix that one first.</h2>
 <p style="position:absolute;left:80px;right:120px;top:810px;font-size:36px;line-height:1.4;color:var(--milk)">I'm Kaothar. I build brands that people recognise in one scroll, for coaches, consultants and experts.</p>
 <div style="position:absolute;left:80px;top:1010px">{pill('Book a call: link in the comments')}</div>
 <div class="foot" style="bottom:64px">{brand()}<span style="color:var(--milk)">Save this for later</span></div></div>''')
if want('6'): build_pdf('post-06-stranger-test',S6,'post-06-stranger-test-carousel')

# ---------- POST 7: One question, a week of posts (radial diagram) ----------
import math
nodes=['A short video answering it','A carousel: 3 things people get wrong','A story poll for your followers','A before and after photo','A reminder post with your booking link','An email or WhatsApp broadcast','A Google Business Profile update']
cx,cy,R=540,800,370
nd=''
for i,t in enumerate(nodes):
    a=-math.pi/2+i*2*math.pi/7; x=cx+R*math.cos(a); y=cy+R*math.sin(a)
    nd+=f'<div style="position:absolute;left:{x-128:.0f}px;top:{y-62:.0f}px;width:256px;height:124px;border-radius:24px;background:var(--esp2);border:2px solid #4A3127;display:flex;gap:12px;align-items:center;padding:0 18px"><span class="serif" style="flex:none;width:44px;height:44px;border-radius:50%;border:2px solid var(--caramel);display:grid;place-items:center;font-size:24px;color:var(--zest)">{i+1}</span><span style="font-size:21px;line-height:1.25;color:var(--biscuit)">{t}</span></div>'
p7=f'''<div class="c dark">
 <h1 style="position:absolute;left:80px;right:80px;top:84px;font-size:84px">One question.<br>A week of posts.</h1>
 <p style="position:absolute;left:80px;right:80px;top:286px;font-size:30px;color:var(--caramel)">Turn the question customers ask most into all of this:</p>
 <svg width="1080" height="1350" style="position:absolute;inset:0"><circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="#4A3127" stroke-width="3" stroke-dasharray="4 14" stroke-linecap="round"/></svg>
 <div style="position:absolute;left:{cx-175}px;top:{cy-175}px;width:350px;height:350px">
  <img src="file://{ST}/local-business.jpg" style="position:absolute;inset:7%;width:86%;height:86%;border-radius:50%;object-fit:cover;object-position:45% 20%;filter:brightness(.55)">
  {ring('#C9A27A',w=1.8,r=3.4)}
  <p class="serif" style="position:absolute;inset:16%;display:grid;place-items:center;text-align:center;font-size:33px;line-height:1.15;color:#fff">"How long does a silk press last?"</p></div>
 {nd}
 <div class="foot" style="bottom:52px">{brand(True)}<span style="color:var(--caramel)">AI writes the drafts. You add the real photos.</span></div></div>'''
if want('7'): render('post-07-one-idea-week','post-07-one-idea-week',p7)

# ---------- POST 8: Abandoned cart (photo cover + phone email mockups) ----------
def phone(inner):
    return f'''<div style="width:470px;height:740px;border-radius:64px;background:var(--esp);padding:18px;box-shadow:0 30px 60px rgba(38,22,15,.18)">
 <div style="width:100%;height:100%;border-radius:48px;background:#fff;overflow:hidden;position:relative">
  <div style="height:56px;display:flex;justify-content:center;align-items:center"><span style="width:120px;height:26px;border-radius:999px;background:var(--esp)"></span></div>
  {inner}</div></div>'''
def email(subject,lines,img=None,btn='Complete my order',extra=''):
    im=f'<div style="height:260px;margin:18px 0;border-radius:18px;overflow:hidden"><img src="file://{img}" style="width:100%;height:100%;object-fit:cover;object-position:50% 40%"></div>' if img else ''
    return f'''<div style="padding:10px 30px">
 <p style="font-size:17px;color:var(--milk)">From: Your store</p>
 <p style="font-size:24px;font-weight:600;line-height:1.25;margin-top:6px;padding-bottom:16px;border-bottom:2px solid var(--line)">{subject}</p>
 {im}{extra}<p style="font-size:20px;line-height:1.45;margin-top:14px">{lines}</p>
 <div style="margin-top:22px;padding:16px;border-radius:999px;background:var(--esp);color:var(--biscuit);text-align:center;font-size:20px;font-weight:600">{btn}</div></div>'''
S8=[]; N8=6
S8.append(f'''<div class="c dark">
 <img src="file://{PH}/1698128255721-f9a9ad2da830.jpg" style="position:absolute;inset:0 0 auto 0;width:100%;height:760px;object-fit:cover;object-position:50% 55%">
 <div style="position:absolute;inset:520px 0 auto 0;height:240px;background:linear-gradient(to bottom,rgba(38,22,15,0),#26160F)"></div>
 <div style="position:absolute;left:80px;top:72px;padding:12px 26px 12px 22px;border-radius:999px;background:var(--biscuit);color:var(--esp)">{brand()}</div>
 <p style="position:absolute;right:80px;top:90px;font-size:24px;color:#fff">1 / {N8}</p>
 <h1 style="position:absolute;left:80px;right:80px;top:700px;font-size:150px;line-height:.95;color:var(--zest)">7 in 10</h1>
 <h2 style="position:absolute;left:80px;right:80px;top:860px;font-size:70px">online carts are left behind before checkout.</h2>
 <p style="position:absolute;left:80px;right:80px;top:1060px;font-size:34px;line-height:1.35;color:var(--caramel)">Three emails bring some of those sales back. Swipe to see them.</p>
 <p style="position:absolute;left:80px;bottom:56px;font-size:20px;color:var(--caramel)">Source: Baymard Institute, average of 50 studies (70.22%)</p></div>''')
mails=[
 ('About 1 hour later','The reminder','Keep it friendly and show exactly what they left. No discount yet.',email('You left something in your cart','Hi Tolu, your order is saved and ready when you are.',f'{PH}/1760565030283-d199530b41bc.jpg')),
 ('The next day','Answer the doubt','Most people stop because of a question. Answer the common ones before they ask.',email('Quick answers before you decide','',None,'Back to my cart','''<div style="margin-top:16px;font-size:20px;line-height:1.4">'''+''.join(f'<p style="padding:14px 0;border-bottom:2px solid var(--line)"><b style="font-weight:600">{q}</b><br><span style="color:var(--milk)">{a}</span></p>' for q,a in [('How fast is delivery?','2 to 4 working days.'),('Can I return it?','Yes, within 14 days.'),('Is it any good?','"Exactly like the photos." Ada, 5 stars')])+'</div>')),
 ('A day or two after','One last nudge','A small reason to finish now, like free delivery, only if it fits your margins.',email('Free delivery on your cart, today only','Your cart is still here, and delivery is on us if you order today.',f'{PH}/1758520387706-791858e84944.jpg','Claim free delivery')),
]
for i,(when,t,why,em) in enumerate(mails):
    S8.append(f'''<div class="c">{logo_top()}{counter(i+2,N8)}
 <div style="position:absolute;left:80px;top:200px;width:410px">
  <p style="font-size:24px;font-weight:600;color:var(--milk)">Email {i+1}</p>
  <h2 style="font-size:74px;margin-top:12px">{t}</h2>
  <div style="margin-top:36px;display:inline-flex;align-items:center;gap:14px;padding:14px 24px;border-radius:999px;border:2px solid var(--esp);font-size:26px;font-weight:600"><span style="width:16px;height:16px;border-radius:50%;background:var(--zest)"></span>{when}</div>
  <p style="font-size:32px;line-height:1.4;margin-top:40px;color:var(--esp)">{why}</p>
 </div>
 <div style="position:absolute;right:70px;top:190px">{phone(em)}</div>
 <div style="position:absolute;left:80px;right:80px;bottom:90px;display:flex;align-items:center;gap:0">
  {''.join(f'<span style="width:28px;height:28px;border-radius:50%;flex:none;{"background:var(--zest)" if j==i else "border:3px solid var(--caramel);background:var(--biscuit)"}"></span>'+('<span style="flex:1;height:3px;background:var(--line)"></span>' if j<2 else '') for j in range(3))}
 </div>
 <div style="position:absolute;left:80px;right:80px;bottom:44px;display:flex;justify-content:space-between;font-size:21px;color:var(--milk)"><span>1 hour</span><span>Next day</span><span>Day 2 or 3</span></div></div>''')
rules=[('Stop when they buy','Nobody wants "you forgot something" after they paid.'),('One button per email','One clear next step: back to the cart.'),('Write like a person','Use their name, short lines, your real store voice.')]
S8.append(f'''<div class="c dark">{logo_top(True)}{counter(5,N8,True)}
 <h2 style="position:absolute;left:80px;right:80px;top:200px;font-size:88px">3 rules that keep it working</h2>
 <div style="position:absolute;left:80px;right:80px;top:470px">
 {''.join(f'<div style="display:flex;gap:30px;padding:38px 0;border-top:2px solid #4A3127"><span class="serif" style="flex:none;font-size:72px;line-height:1;color:var(--zest);width:70px">{i+1}</span><div><p class="serif" style="font-size:50px;line-height:1.1">{t}</p><p style="font-size:30px;line-height:1.4;margin-top:12px;color:var(--caramel)">{d}</p></div></div>' for i,(t,d) in enumerate(rules))}
 </div>
 <p style="position:absolute;left:80px;bottom:64px;font-size:28px;color:var(--biscuit)">Works in Klaviyo, Mailchimp and Shopify's own email tool.</p></div>''')
S8.append(f'''<div class="c">{counter(6,N8)}
 <div style="position:absolute;left:80px;top:150px;width:360px;height:360px">
  <img src="file://{A}/kaothar-pink-headwrap.jpg" style="position:absolute;inset:7%;width:86%;height:86%;border-radius:50%;object-fit:cover;object-position:52% 34%">{ring('#7A4A2E')}</div>
 <h2 style="position:absolute;left:80px;right:80px;top:580px;font-size:92px">Want this running in your store?</h2>
 <p style="position:absolute;left:80px;right:120px;top:810px;font-size:36px;line-height:1.4;color:var(--milk)">I'm Kaothar. I set up the email flows that bring online shoppers back, so sales don't depend on you remembering to follow up.</p>
 <div style="position:absolute;left:80px;top:1040px">{pill('Book a call: link in the comments')}</div>
 <div class="foot" style="bottom:64px">{brand()}<span style="color:var(--milk)">Save this for later</span></div></div>''')
if want('8'): build_pdf('post-08-abandoned-cart',S8,'post-08-abandoned-cart-carousel')

# ---------- POST 9: Boost vs Ads Manager (split comparison) ----------
rows=[('Starts from','A post you already shared','A goal you choose first'),('Goals','More reach, visits or messages','Sales, leads, bookings, messages and more'),('Targeting','Fewer options','Full targeting, including people who visited your site or messaged you'),('Testing','One version','Test versions side by side'),('Best for','More eyes on a post that is already doing well','Bringing in customers')]
rw=''.join(f'''<div style="display:grid;grid-template-columns:1fr 1fr;border-top:2px solid {'var(--line)'}">
 <div style="padding:20px 40px 20px 80px"><p style="font-size:20px;font-weight:600;color:var(--milk)">{a}</p><p style="font-size:30px;line-height:1.3;margin-top:6px">{b}</p></div>
 <div style="padding:20px 80px 20px 40px;background:var(--esp);color:var(--biscuit)"><p style="font-size:20px;font-weight:600;color:var(--caramel)">{a}</p><p style="font-size:30px;line-height:1.3;margin-top:6px">{c}</p></div></div>''' for a,b,c in rows)
p9=f'''<div class="c" style="background:linear-gradient(to right,var(--biscuit) 50%,var(--esp) 50%)">
 <div style="position:absolute;left:80px;top:90px;width:420px"><p style="font-size:26px;font-weight:600;color:var(--milk)">Getting likes</p><h2 style="font-size:68px;margin-top:10px">Boost a post</h2></div>
 <div style="position:absolute;left:600px;top:90px;width:420px;color:var(--biscuit)"><p style="font-size:26px;font-weight:600;color:var(--zest)">Getting customers</p><h2 style="font-size:68px;margin-top:10px">Ads Manager</h2></div>
 <div style="position:absolute;left:480px;top:165px;z-index:2;width:120px;height:120px;border-radius:50%;background:var(--zest);display:grid;place-items:center;border:8px solid var(--biscuit)"><span class="serif" style="font-size:46px">vs</span></div>
 <div style="position:absolute;left:0;right:0;top:360px">{rw}</div>
 <div style="position:absolute;left:0;right:0;bottom:110px;height:110px;display:grid;grid-template-columns:1fr 1fr">
  <div style="padding:0 40px 0 80px"><p class="serif" style="font-size:36px;line-height:1.15">Want likes? Boosting is fine.</p></div>
  <div style="padding:0 80px 0 40px;color:var(--biscuit)"><p class="serif" style="font-size:36px;line-height:1.15;color:var(--zest)">Want customers? Start with one goal.</p></div></div>
 <div style="position:absolute;left:80px;bottom:44px">{brand()}</div>
 <p style="position:absolute;right:80px;bottom:52px;font-size:22px;color:var(--caramel)">Facebook and Instagram ads</p></div>'''
if want('9'): render('post-09-boost-vs-ads','post-09-boost-vs-ads',p9)

# ---------- POST 10: After they say yes (photo + timeline) ----------
steps=[('Straight away','A thank-you message and their receipt'),('A few minutes later','A welcome email that explains what happens next'),('In the same email','A link to book the first session'),('Before you meet','A short form with what you need to know'),('The day before','A reminder, so nobody forgets')]
tl=''.join(f'''<div style="position:relative;padding:0 0 34px 84px">
 <span style="position:absolute;left:0;top:2px;width:46px;height:46px;border-radius:50%;background:var(--biscuit);border:3px solid var(--milk);display:grid;place-items:center"><span style="width:14px;height:14px;border-radius:50%;background:var(--milk)"></span></span>
 <p style="font-size:22px;font-weight:600;color:var(--milk)">{w}</p><p style="font-size:32px;line-height:1.3;margin-top:4px">{t}</p></div>''' for w,t in steps)
p10=f'''<div class="c">
 <div style="position:absolute;right:60px;top:60px;width:420px;height:420px">
  <img src="file://{A}/kaothar-black-blazer.jpg" style="position:absolute;inset:7%;width:86%;height:86%;border-radius:50%;object-fit:cover;object-position:50% 22%">{ring('#7A4A2E')}</div>
 <h1 style="position:absolute;left:80px;width:540px;top:110px;font-size:92px;line-height:1.02">After they say yes</h1>
 <p style="position:absolute;left:80px;width:520px;top:345px;font-size:31px;line-height:1.4;color:var(--milk)">What a new client gets from you, without you sending a thing:</p>
 <div style="position:absolute;left:80px;right:80px;top:540px">
  <div style="position:absolute;left:21px;top:20px;bottom:60px;width:3px;background:var(--line)"></div>
  {tl}
  <div style="position:relative;padding:0 0 0 84px">
   <span style="position:absolute;left:0;top:-2px;width:46px;height:46px;border-radius:50%;background:var(--zest)"></span>
   <p style="font-size:22px;font-weight:600;color:var(--esp)">You</p><p class="serif" style="font-size:42px;line-height:1.15;margin-top:4px">Turn up to the first call already knowing their goals.</p></div>
 </div>
 <div class="foot" style="bottom:52px;border-top:2px solid var(--line);padding-top:26px">{brand()}<span style="color:var(--milk)">Built in Make.com or Zapier</span></div></div>'''
if want('10'): render('post-10-after-yes','post-10-after-yes',p10)
