from design import *
# POST 1: intro card
p1=f'''<div class="c">
 <img src="file://{A}/lockup-horizontal-notag-colour.svg" style="position:absolute;left:80px;top:72px;height:52px">
 <p style="position:absolute;right:80px;top:84px;font-size:26px;color:var(--milk)">Back on LinkedIn</p>
 <div style="position:absolute;left:250px;top:190px;width:580px;height:580px">
   <img src="file://{A}/kaothar-pink-headwrap.jpg" style="position:absolute;inset:7%;width:86%;height:86%;border-radius:50%;object-fit:cover;object-position:52% 34%">
   {ring('#7A4A2E')}
 </div>
 <h1 style="position:absolute;left:80px;right:80px;top:830px;font-size:80px;text-align:center">Marketing that gets you noticed. AI that does the busywork.</h1>
 <div class="foot" style="border-top:2px solid var(--line);padding-top:30px">
   <p><b style="font-weight:600">Kaothar Oladosu</b><br><span style="color:var(--milk)">Social media marketing and AI automation</span></p>
   <p style="text-align:right"><span class="serif" style="font-size:56px;color:var(--zest);line-height:1">70+</span><br><span style="color:var(--milk)">businesses since 2022</span></p>
 </div></div>'''
render('post-01-im-back','post-01-im-back',p1)

# POST 3: 42 hours stat
p3=f'''<div class="c dark">
 <p style="position:absolute;left:80px;right:80px;top:96px;font-size:40px;line-height:1.3;color:var(--biscuit)">The average time companies took to reply to a new online enquiry:</p>
 <div style="position:absolute;left:190px;top:300px;width:700px;height:700px">
   {ring('#C9A27A',w=1.6,r=3)}
   <div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center">
     <span class="serif" style="font-size:300px;line-height:.9;color:var(--zest)">42</span>
     <span class="serif" style="font-size:84px;margin-top:6px">hours</span>
   </div>
 </div>
 <p style="position:absolute;left:80px;right:80px;top:1050px;font-size:34px;line-height:1.35;color:var(--caramel)">Reply within an hour and you're nearly <b style="color:var(--biscuit);font-weight:600">7 times</b> as likely to reach a decision maker.</p>
 <div class="foot" style="bottom:56px;align-items:flex-end">
   <p style="font-size:20px;line-height:1.4;color:var(--caramel);max-width:620px">Source: Oldroyd, McElheran and Elkington, "The Short Life of Online Sales Leads", Harvard Business Review, 2011.</p>
   {brand(True)}
 </div></div>'''
render('post-03-42-hours','post-03-42-hours',p3)

# POST 5: hand to AI vs keep human
ai=['The first reply to every new DM','Answers to the questions you get every week','Reminder and follow-up emails','One idea turned into captions for each platform','Sorting leads so you see the warm ones first']
hu=['Your story and why you started','Your face, photos and real behind-the-scenes','Pricing decisions and custom quotes','Complaints and difficult conversations','The final read before anything goes out']
li=lambda xs,col:''.join(f'<li style="display:flex;gap:16px;margin-top:22px"><span style="flex:none;width:16px;height:16px;border-radius:50%;border:2.5px solid {col};margin-top:12px"></span><span>{x}</span></li>' for x in xs)
p5=f'''<div class="c">
 <h1 style="position:absolute;left:80px;right:80px;top:88px;font-size:86px">Hand it to AI.<br>Keep it human.</h1>
 <div style="position:absolute;left:80px;right:80px;top:350px;bottom:200px;display:grid;grid-template-columns:1fr 1fr;gap:28px">
  <div style="background:var(--esp);color:var(--biscuit);border-radius:36px;padding:48px 40px">
   <div style="display:block;width:64px;height:64px;position:relative">{ring('#C9A27A',w=7,r=8)}</div>
   <h2 style="font-size:50px;margin-top:22px">Hand to AI</h2>
   <ul style="list-style:none;margin:8px 0 0;padding:0;font-size:29px;line-height:1.3;color:var(--caramel)">{li(ai,'#EE8A2A')}</ul>
  </div>
  <div style="background:var(--raised);border:2px solid var(--line);border-radius:36px;padding:48px 40px">
   <img src="file://{A}/kaothar-white-wall.jpg" style="display:block;width:64px;height:64px;border-radius:50%;object-fit:cover;object-position:50% 30%">
   <h2 style="font-size:50px;margin-top:22px">Keep human</h2>
   <ul style="list-style:none;margin:8px 0 0;padding:0;font-size:29px;line-height:1.3;color:var(--milk)">{li(hu,'#7A4A2E')}</ul>
  </div>
 </div>
 <p style="position:absolute;left:80px;right:80px;bottom:130px;font-size:30px;color:var(--milk)">Automate the repetitive work. Keep what makes people trust you.</p>
 <div class="foot" style="bottom:52px">{brand()}<span style="color:var(--milk)">Marketing and AI automation</span></div>
</div>'''
render('post-05-ai-vs-human','post-05-ai-vs-human',p5)
