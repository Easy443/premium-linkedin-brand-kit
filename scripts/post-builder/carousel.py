from design import *
F='post-02-five-follow-ups-carousel'; N=9
def counter(i,dark=False): return f'<p style="position:absolute;right:80px;top:84px;font-size:24px;color:{"var(--caramel)" if dark else "var(--milk)"}">{i} / {N}</p>'
def logo_top(dark=False): return f'<div style="position:absolute;left:80px;top:72px">{brand(dark)}</div>'
slides=[]
slides.append(f'''<div class="c dark">{logo_top(True)}{counter(1,True)}
 <div style="position:absolute;right:-250px;top:820px;width:720px;height:720px;transform:rotate(-90deg)">{ring('#C9A27A',w=1.4,r=2.8)}</div>
 <h1 style="position:absolute;left:80px;width:820px;top:330px;font-size:112px;line-height:1.02">5 follow-ups you can stop doing by hand</h1>
 <p style="position:absolute;left:80px;width:540px;top:860px;font-size:38px;line-height:1.35;color:var(--caramel)">Set them up once. They answer your customers every day, even at 2am.</p>
 <p style="position:absolute;left:80px;bottom:80px;font-size:28px;color:var(--biscuit)">Swipe to see all five</p></div>''')
slides.append(f'''<div class="c">{logo_top()}{counter(2)}
 <h2 style="position:absolute;left:80px;right:80px;top:300px;font-size:84px">Most enquiries don't go cold because people lose interest.</h2>
 <p class="serif" style="position:absolute;left:80px;right:80px;top:700px;font-size:60px;line-height:1.1;color:var(--zest)">They go cold because nobody replied in time.</p>
 <p style="position:absolute;left:80px;right:80px;bottom:110px;font-size:34px;line-height:1.4;color:var(--milk);border-top:2px solid var(--line);padding-top:36px">Here are the 5 replies I'd hand to automation first.</p></div>''')
items=[
 ('The first reply to every DM','Replies in seconds with your prices, opening hours or a link to book or buy.',['Meta Business Suite instant replies and FAQs','ManyChat keyword replies'],'Any business that gets DMs on Instagram or Facebook.'),
 ('The instant reply to a new lead','Someone fills in your website form. They get an email or WhatsApp message straight away with the next step and a booking link.',['Make.com','Zapier','Your email tool'],'Coaches, consultants, clinics and service businesses.'),
 ('Booking reminders','A reminder the day before and a few hours before each appointment, with an easy way to reschedule, so fewer people forget.',['Most booking tools have this built in: Calendly, Cal.com, Fresha'],'Salons, clinics and consultants.'),
 ('The abandoned cart email','A shopper leaves items in their cart. A friendly email reminds them later that day, with the items pictured.',['Shopify (built in)','Klaviyo','Mailchimp'],'Online stores.'),
 ('The review request','A thank-you message a few days after a purchase or visit, with a direct link to leave a review.',['Make.com','Zapier','Your store or booking app'],'Local businesses and online stores.'),
]
PHOTOS=[('1653762379954-8943c787e78b','50% 35%'),('1602016736566-7ed6a58894bd','50% 60%'),('1580618672591-eb180b1a973f','55% 40%'),('1563013544-824ae1b704d3','50% 45%'),('1758520387469-30e8ed486f92','50% 30%')]
for k,(t,what,tools,good) in enumerate(items):
    chips=''.join(f'<span style="display:inline-block;margin:0 12px 12px 0;padding:10px 20px;border-radius:999px;background:var(--raised);border:2px solid var(--line);font-size:24px">{x}</span>' for x in tools)
    ph,pos=PHOTOS[k]
    slides.append(f'''<div class="c">{logo_top()}{counter(k+3)}
 <div style="position:absolute;left:80px;right:80px;top:168px;height:420px;border-radius:32px;overflow:hidden;background:var(--line)">
  <img src="file://{P}/_build/photos/{ph}.jpg" style="width:100%;height:100%;object-fit:cover;object-position:{pos}">
 </div>
 <div style="position:absolute;left:56px;top:516px;width:136px;height:136px;border-radius:50%;background:var(--biscuit)">
  <div style="position:absolute;inset:10px">{ring('#7A4A2E',w=3.2,r=5.5)}<span class="serif" style="position:absolute;inset:0;display:grid;place-items:center;font-size:66px;color:var(--zest)">{k+1}</span></div></div>
 <div style="position:absolute;left:80px;right:80px;top:680px">
  <h2 style="font-size:64px;margin:0 0 34px">{t}</h2>
  <p style="font-size:22px;font-weight:600;color:var(--milk)">What it does</p>
  <p style="font-size:31px;line-height:1.36;margin-top:8px">{what}</p>
  <p style="font-size:22px;font-weight:600;color:var(--milk);margin-top:28px">Tools that can do it</p>
  <div style="margin-top:12px">{chips}</div>
 </div>
 <p style="position:absolute;left:80px;right:80px;bottom:64px;font-size:26px;color:var(--milk);border-top:2px solid var(--line);padding-top:22px"><b style="color:var(--esp);font-weight:600">Good for:</b> {good}</p></div>''')
dots=''.join(f'<span class="serif" style="width:110px;height:110px;border-radius:50%;display:grid;place-items:center;font-size:48px;{"background:var(--zest);color:var(--esp)" if i==0 else "border:3px solid var(--line);color:var(--milk)"}">{i+1}</span>' for i in range(5))
slides.append(f'''<div class="c">{logo_top()}{counter(8)}
 <h2 style="position:absolute;left:80px;right:80px;top:300px;font-size:96px">Don't set up all five this week.</h2>
 <div style="position:absolute;left:80px;right:80px;top:640px;display:flex;gap:24px">{dots}</div>
 <p style="position:absolute;left:80px;right:80px;top:820px;font-size:40px;line-height:1.38">Pick the one where you lose the most customers. Get it running. Then add the next.</p></div>''')
slides.append(f'''<div class="c dark">{counter(9,True)}
 <div style="position:absolute;left:80px;top:150px;width:380px;height:380px">
  <img src="file://{A}/kaothar-white-wall.jpg" style="position:absolute;inset:7%;width:86%;height:86%;border-radius:50%;object-fit:cover;object-position:50% 30%">{ring('#C9A27A')}</div>
 <h2 style="position:absolute;left:80px;right:80px;top:600px;font-size:92px">Want these set up for you?</h2>
 <p style="position:absolute;left:80px;right:110px;top:830px;font-size:36px;line-height:1.4;color:var(--caramel)">I'm Kaothar. I set up marketing and automation for professional brands, online stores and local businesses.</p>
 <div style="position:absolute;left:80px;top:1040px;padding:26px 44px;border-radius:999px;background:var(--zest);color:var(--esp);font-size:34px;font-weight:600">Book a call: link in the comments</div>
 <div class="foot" style="bottom:64px">{brand(True)}<span style="color:var(--caramel)">Save this for later</span></div></div>''')
assert len(slides)==N
d=f'{P}/{F}'; os.makedirs(d+'/slides',exist_ok=True); pngs=[]
for i,b in enumerate(slides,1):
    hp=f'{d}/slides/slide-{i:02d}.html'; open(hp,'w').write(page(b))
    big=f'{d}/slides/slide-{i:02d}.png'; shot(hp,big); pngs.append(big); print('slide',i)
ims=[Image.open(p).convert('RGB') for p in pngs]
ims[0].save(f'{d}/post-02-five-follow-ups-carousel.pdf',save_all=True,append_images=ims[1:],resolution=200,quality=90)
# contact sheet
sheet=Image.new('RGB',(540*5+40,675*2+30),'#F3E8DA')
for i,im in enumerate(ims):
    t=im.resize((540,675),Image.LANCZOS); sheet.paste(t,(10+(i%5)*(540+5),10+(i//5)*(675+10)))
sheet.save(f'{d}/carousel-preview.jpg',quality=82)
