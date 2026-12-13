from design import *
import shutil, html
posts=[
 dict(n=1,folder='post-01-im-back',title='Back on LinkedIn: what 70+ businesses taught me',when='Tue 15 Dec, 8:30 am WAT',fmt='Single image',files=['post-01-im-back-1080x1350.png'],thumb='post-01-im-back-1080x1350.png',
  comment='If you want help getting seen and answering every enquiry fast, you can find me here: kaotharoladosu.vercel.app',
  alt='Kaothar Oladosu smiling in a pink headwrap inside a circular brown ring with an orange dot, above the words: Marketing that gets you noticed. AI that does the busywork. 70+ businesses since 2022.',
  confirm=['The story that enquiries sometimes sat unanswered for days is your real experience','The industries listed (fashion, beauty, healthcare, digital products, Amazon sellers)']),
 dict(n=2,folder='post-02-five-follow-ups-carousel',title='5 follow-ups you can stop doing by hand',when='Thu 17 Dec, 8:30 am WAT',fmt='Carousel (PDF document post, 9 slides)',files=['post-02-five-follow-ups-carousel.pdf'],thumb='slides/slide-01.png',
  comment='Want any of these set up for your business? Book a call here: kaotharoladosu.vercel.app',
  alt='Document title for LinkedIn: 5 follow-ups you can stop doing by hand',
  confirm=['You are happy recommending each tool named (Meta Business Suite, ManyChat, Make.com, Zapier, Calendly, Cal.com, Fresha, Shopify, Klaviyo, Mailchimp)']),
 dict(n=3,folder='post-03-42-hours',title='42 hours: the cost of a slow reply',when='Mon 21 Dec, 8:30 am WAT',fmt='Single image (stat card)',files=['post-03-42-hours-1080x1350.png'],thumb='post-03-42-hours-1080x1350.png',
  comment='Source: James Oldroyd, Kristina McElheran and David Elkington, "The Short Life of Online Sales Leads", Harvard Business Review, March 2011.',
  alt='Dark brown card with a large orange number 42 and the word hours inside a ring. Text: The average time companies took to reply to a new online enquiry. Reply within an hour and you are nearly 7 times as likely to reach a decision maker. Source: Harvard Business Review, 2011.',
  confirm=['The line "Looking at small business inboxes today, a lot of us still aren\'t" matches what you see']),
 dict(n=4,folder='post-04-2am-dm-video',title='The 2am DM (video)',when='Wed 23 Dec, 8:30 am WAT',fmt='Video, 34 s, 1080x1350, stock footage with soft music; all text on screen so it works muted. A silent copy is included if you prefer no music',files=['post-04-2am-dm-video-with-music.mp4','post-04-2am-dm-video-silent.mp4','post-04-cover-thumbnail.png'],thumb='post-04-cover-thumbnail.png',
  comment='This is the kind of setup I build. Book a call here: kaotharoladosu.vercel.app',
  alt='Video example: a customer messages a business at 2:07 am. Without a system, the reply comes at 11:15 am and the customer has booked elsewhere. With one automation, an instant reply at 2:08 am shares prices and free Saturday slots, and the customer books at 2:11 am. Ends with Kaothar Oladosu and Book a call.',
  confirm=['Nothing to confirm. The video is labelled "Example" on screen']),
 dict(n=5,folder='post-05-ai-vs-human',title='Hand it to AI. Keep it human.',when='Tue 5 Jan, 8:30 am WAT',fmt='Single image',files=['post-05-ai-vs-human-1080x1350.png'],thumb='post-05-ai-vs-human-1080x1350.png',
  comment='If you want help deciding what to automate first, book a call here: kaotharoladosu.vercel.app',
  alt='Two cards. Hand to AI: first replies to DMs, common questions, reminder emails, captions for each platform, sorting leads. Keep human: your story, your face and photos, pricing, complaints, the final read before anything goes out.',
  confirm=['You tell clients to keep AI away from these things (this is written as your view)']),
]
OUT=os.path.expanduser('~/Kaothar-Oladosu-Brand/linkedin/Kaothar LinkedIn Posts 1 to 5')
if os.path.exists(OUT): shutil.rmtree(OUT)
os.makedirs(OUT)
blocks=''
for p in posts:
    d=f"{P}/{p['folder']}"; cap=open(d+'/caption.txt').read().strip()
    open(d+'/alt-text.txt','w').write(p['alt']+'\n'); open(d+'/first-comment.txt','w').write(p['comment']+'\n')
    sub=f"{OUT}/Post {p['n']} - {p['when'].split(',')[0]}"; os.makedirs(sub)
    for f in p['files']: shutil.copy(f'{d}/{f}',sub)
    for f in ['caption.txt','alt-text.txt','first-comment.txt']: shutil.copy(f'{d}/{f}',sub)
    conf=''.join(f'<li>{html.escape(c)}</li>' for c in p['confirm'])
    blocks+=f'''<section class="post"><div class="top"><img class="th" src="file://{d}/{p['thumb']}"><div>
     <p class="n">Post {p['n']}</p><h2>{html.escape(p['title'])}</h2>
     <p class="meta"><b>When:</b> {p['when']}<br><b>Format:</b> {p['fmt']}<br><b>Upload:</b> {', '.join(p['files'])}</p>
     <p class="meta"><b>Kaothar to confirm:</b></p><ul>{conf}</ul></div></div>
     <p class="lab">Caption (paste as is)</p><pre>{html.escape(cap)}</pre>
     <p class="lab">First comment (post it right after publishing)</p><pre>{html.escape(p['comment'])}</pre>
     <p class="lab">Alt text</p><p class="small">{html.escape(p['alt'])}</p></section>'''
g=f'''<!doctype html><html><head><meta charset="utf-8"><style>{CSS}
@page{{size:A4;margin:16mm}} body{{font-family:HG;color:var(--esp);font-size:11pt;line-height:1.45}}
h1{{font-size:30pt}} h2{{font-size:18pt;margin:2px 0 8px}} .n{{color:var(--zest);font-weight:600}}
.post{{break-before:page}} .top{{display:flex;gap:18px}} .th{{width:52mm;height:65mm;object-fit:cover;border-radius:6px;border:1px solid var(--line)}}
.meta{{margin:6px 0}} ul{{margin:4px 0 0 16px;padding:0}} .lab{{margin-top:14px;font-weight:600;color:var(--milk)}}
pre{{white-space:pre-wrap;font-family:HG;font-size:10pt;background:#FBF6EF;border:1px solid var(--line);border-radius:6px;padding:10px 12px;margin:4px 0}}
.small{{font-size:9.5pt}} .intro li{{margin:5px 0}}</style></head><body>
<img src="file://{A}/lockup-horizontal-notag-colour.svg" style="height:13mm">
<h1 style="margin-top:14mm">LinkedIn posts 1 to 5</h1>
<p style="font-size:13pt;color:var(--milk)">Kaothar's first five posts back on LinkedIn: one story, one carousel, one stat, one video and one opinion post.</p>
<ul class="intro">
<li><b>How to post:</b> paste the caption, upload the file, publish, then add the first comment straight away. Links go in the comment, not the caption, because LinkedIn shows posts with links to fewer people.</li>
<li><b>Carousel:</b> on LinkedIn choose "Add a document", upload the PDF and use the title in alt-text.txt.</li>
<li><b>Video:</b> upload the MP4 and pick post-04-cover-thumbnail.png as the thumbnail if LinkedIn offers it.</li>
<li><b>Best times:</b> Tuesday to Thursday mornings work best for most professional audiences. Times here are West Africa Time; move them if most of her clients are elsewhere.</li>
<li><b>After posting:</b> reply to every comment in the first hour. Comments count more than likes.</li>
<li><b>Website link:</b> comments point to kaotharoladosu.vercel.app until the domain and booking link are ready.</li>
<li><b>Facts:</b> the Harvard Business Review figures in post 3 are cited in the first comment. Nothing else uses outside numbers. "70+ businesses since 2022" is her own claim.</li>
</ul>{blocks}</body></html>'''
hp=f'{P}/_build/guide.html'; open(hp,'w').write(g)
subprocess.run([CHROME,'--headless=new','--disable-gpu','--allow-file-access-from-files','--no-pdf-header-footer','--virtual-time-budget=3000',f'--print-to-pdf={OUT}/00 START HERE - Posting Guide.pdf','file://'+hp],stderr=subprocess.DEVNULL,timeout=90)
print(OUT)
