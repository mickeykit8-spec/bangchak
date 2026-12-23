"""Longer copy for the guide. {b} is the path back to the site root."""
NEXT = {
 'food/': 'Roast duck on the corner, pork soup at six in the morning, crab curry at No. 120.',
 'street-food/': 'The market by Soi 95 and the shophouse kitchens on the soi.',
 'stay/': 'Two hostels, a house for 12 and a loft opening later.',
 'essentials/': '7-Eleven, pharmacy, cash, laundry and a clinic.',
 'local-shops/': 'Haircut, massage, laundry and a gym.',
 'things-to-do/': 'An easy day on foot and one stop on the BTS.',
 'places-to-visit/': 'Temples, the green bend of the river and Cloud 11.',
 'getting-here/': 'From the platform, from the airport, and a line to show the driver.',
 'map/': 'The main doors on the real street plan.',
 'businesses/': 'The main listings, with hours, phone and what we could not confirm.',
 'guide/': 'All eight guide pages in one list.',
 'blogs/': 'Where to stay, how to arrive and a day of eating.',
 'submit/': 'Add your shop. It is free.',
 'b/72-house/': 'Café, four rooms and a rooftop, in 3D.',
}
FAQ = [
 ('Which BTS station is closest to Soi Sukhumvit 95/1?', 'BTS Bang Chak (E10) on the Sukhumvit Line. The soi starts beside the station, about 60 metres from exit 1.'),
 ('How far is Soi Sukhumvit 95/1 from Suvarnabhumi Airport?', 'About 15 km in a straight line, more by road. Take a taxi or Grab, or the Airport Rail Link to Phaya Thai and the BTS Sukhumvit Line east to Bang Chak. <a href="getting-here/">Both routes, step by step</a>'),
 ('Is there a market near BTS Bang Chak?', 'Yes. Bang Chak Market is by Soi 95, two or three minutes on foot from BTS exit 1. It is listed as open every day from 6:00 to 21:00.'),
 ('Can I book Thaithong 73 yet?', 'No. It is not furnished yet. You can <a href="b/thaithong-73/">walk through the design preview</a>, and <a href="b/72-house/">72 House &amp; Cafe</a> is open for groups of up to 12.'),
 ('Is this a tourist area?', 'Not really. People live here and take the train to work. It is quiet in the evening and most kitchens close by nine. The sights are <a href="places-to-visit/">a short ride away</a>.'),
]
ORDER = '''<ol class="how"><li><h3>Point, then hold up fingers</h3><p>Nobody minds. If you want to ask the price, say <span lang="th">เท่าไหร่</span> (tao rai).</p></li>
<li><h3>Say how spicy</h3><p><span lang="th">ไม่เผ็ด</span> (mai pet) is not spicy, <span lang="th">เผ็ดน้อย</span> (pet noi) is a little. The curries at khanom jeen shops are cooked already, so ask which one is mild.</p></li>
<li><h3>Pork soup has offal in it</h3><p>At Lung Pin and Jae Jiab the clear soup comes with liver, intestine and blood tofu. To get only the meat, say <span lang="th">เอาแต่เนื้อหมู ไม่ใส่เครื่องในกับเลือด</span> (ao tae nuea moo, mai sai krueang nai gap lueat), or show them this line.</p></li>
<li><h3>Carry small notes</h3><p>Most stalls take cash or a Thai bank QR code. Foreign cards will not work.</p></li></ol>'''
WHICH = '''<ul class="ds"><li><span class="pl">50</span><div><h3>On your own and on a budget</h3><p>A dorm bed at Hostel 24 or AJAR Hostel. Compare that week’s prices, they are about a minute apart.</p></div><p class="h">Hostel 24: 099 226 9178. AJAR: Hostelworld, Agoda or Trip.com</p></li>
<li><span class="pl">72</span><div><h3>A family or a group of friends, up to 12</h3><p>72 House &amp; Cafe. Four bedrooms and a rooftop to yourselves. Not the right house for toddlers or anyone who struggles with stairs.</p></div><p class="h">Book on Airbnb, two nights minimum</p></li>
<li><span class="pl">73</span><div><h3>A group of up to 8, later on</h3><p>Thaithong 73, once it is furnished.</p></div><p class="h">Not open yet</p></li>
<li><span class="pl st">BTS</span><div><h3>You need a lift, a cot, or bars downstairs</h3><p>Then this is the wrong soi. Neither of our houses has a lift. Look for a hotel around On Nut or Asok, on the same train line, and come here for lunch.</p></div><p class="h">One stop to On Nut, the city side</p></li></ul>'''
NUMBERS = '''<ul class="ds"><li><span class="pl">1669</span><div><h3>Ambulance</h3><p>Free, all day and night.</p></div><p class="h">Call from any phone</p></li>
<li><span class="pl">1155</span><div><h3>Tourist Police</h3><p>English spoken. For theft, scams and lost passports.</p></div><p class="h">Call from any phone</p></li>
<li><span class="pl">191</span><div><h3>Police</h3><p>For emergencies.</p></div><p class="h">Call from any phone</p></li></ul>'''
TODO_FOOT = '''<ul class="ds"><li><span class="pl st">Market</span><div><h3><a href="{b}b/bang-chak-market/">Walk Bang Chak Market before nine</a></h3><p>Go early for breakfast, then come back for som tam from 11:00.</p></div><p class="h">Daily from 6:00</p></li>
<li><span class="pl">72</span><div><h3><a href="{b}b/72-house/">Sit down for coffee at No. 72</a></h3><p>One long table and quiet mornings. This one is ours.</p></div><p class="h">Mon to Sat 9:00 to 18:00, cash only</p></li>
<li><span class="pl">55</span><div><h3><a href="{b}b/asa-matcha/">Find the matcha bar inside the beauty salon</a></h3><p>Go in through Namtal Beauty Studio.</p></div><p class="h">Daily from 10:00, Tue to Fri from 7:30</p></li>
<li><span class="pl st">Soi 97</span><div><h3>Phloen Phra Khanong Pocket Park</h3><p>A small new park for a morning or evening stretch.</p></div><p class="h">Daily 6:00 to 9:00 and 15:00 to 20:00</p></li></ul>'''
RAIN = '''<p class="lead">Take the train one stop to Punnawithi and go straight into True Digital Park without going outside. If you would rather stay close, <a href="{b}food/">Rosdee</a> is big, dry and open into the evening.</p>'''
WALK_IN = '''<ol class="how"><li><h3>Leave by exit 1</h3><p>It is the exit on the same side of Sukhumvit as the soi.</p></li>
<li><h3>Walk back towards On Nut</h3><p>Keep the road on your left for about 60 metres.</p></li>
<li><h3>Turn right just before Rosdee</h3><p>The big duck restaurant is on the far corner. The street sign says <span lang="th">ซอยสุขุมวิท 95/1</span>.</p></li>
<li><h3>Count the house numbers</h3><p>No. 50 is about 175 metres from the station, No. 72 about 225 metres and No. 120 about 310 metres.</p></li></ol>'''
AIRPORT = '''<ul class="ds"><li><span class="pl st">BKK</span><div><h3>Suvarnabhumi by taxi</h3><p>Follow the signs to the public taxi queue on level 1. The meter runs, plus a 50 baht airport fee, and you pay the expressway tolls. Look up the Grab price first, so you know what is fair.</p></div><p class="h">About 15 km as the crow flies. Best choice with luggage or a group</p></li>
<li><span class="pl st">BKK</span><div><h3>Suvarnabhumi by train</h3><p>Airport Rail Link to Phaya Thai, the last stop. Change to the BTS Sukhumvit Line heading east and get off at Bang Chak (E10).</p></div><p class="h">No traffic, one change. Trains stop around midnight</p></li>
<li><span class="pl st">DMK</span><div><h3>Don Mueang</h3><p>Taxi or Grab is simplest. By rail: SRT Red Line to Krung Thep Aphiwat, MRT Blue Line from Bang Sue to Sukhumvit, then BTS from Asok to Bang Chak.</p></div><p class="h">Two changes by rail</p></li></ul>'''
ABOUT = '''<ul class="ds"><li><span class="pl st">BTS</span><div><h3>Skytrain</h3><p>Runs from early morning to around midnight. Check the BTS app for the first and last train from Bang Chak.</p></div><p class="h">Fares go by distance and change on January 1, 2027, so check the BTS app</p></li>
<li><span class="pl st">Bike</span><div><h3>Motorbike taxi</h3><p>Riders in numbered vests wait by the station. Ask the fare first and ask for a helmet.</p></div><p class="h">Up to 25 baht for the first 2 km, then about 5 a kilometre</p></li>
<li><span class="pl st">Car</span><div><h3>Grab, Bolt or a street taxi</h3><p>Set the pick-up at Rosdee on the corner, which drivers can find by name.</p></div><p class="h">Sukhumvit is slow from about 17:00 to 19:00</p></li></ul>'''
SUBMIT = '''<section class="sec" id="list"><div class="in"><div class="lgs" role="group" aria-label="ภาษา / Language" hidden><button type="button" data-lgb="th" lang="th">ภาษาไทย</button><button type="button" data-lgb="en">English</button></div><div class="lg" data-lg="th" lang="th"><div class="cols"><div><h2>ลงร้านในไกด์นี้ได้ฟรี</h2><p class="lead">มีร้านอยู่ในซอยสุขุมวิท 95/1 หรือแถวบีทีเอสบางจาก ส่งชื่อร้าน ที่อยู่ เวลาเปิด-ปิด และเบอร์โทรมาได้เลย เราเช็กข้อมูลก่อนลงให้ทุกร้าน ถ้าจะแก้ข้อมูลเดิมก็ใช้ฟอร์มนี้ได้</p><form class="f" data-list="th" style="margin-top:26px"><label>ชื่อร้าน<input name="name" id="t-name" required></label><label>ที่อยู่<small>บ้านเลขที่และซอย</small><input name="address" id="t-address" required></label><label>เวลาเปิด-ปิด<small>เช่น จันทร์-เสาร์ 9.00-18.00 น.</small><input name="hours" id="t-hours"></label><label>เบอร์โทร<input name="phone" id="t-phone" type="tel"></label><label>รายละเอียดเพิ่มเติม (ถ้ามี)<textarea name="note" id="t-note"></textarea></label><button class="btn" type="submit">สร้างข้อความ</button></form></div><div><h2>ขั้นตอนหลังส่งข้อมูล</h2><ol class="how"><li><h3>เราเช็กข้อมูล</h3><p>เช็กจาก Google Maps หรือเพจของร้าน หรือเดินไปดูที่ร้านเอง</p></li><li><h3>ลงให้ฟรี</h3><p>ไม่มีค่าใช้จ่าย และไม่มีการจัดอันดับร้าน</p></li><li><h3>แก้ไขได้ตลอด</h3><p>เปลี่ยนเวลา เปลี่ยนเบอร์ หรือเลิกกิจการแล้ว บอกเราได้เลย เราแก้ให้</p></li></ol></div></div></div><div class="lg" data-lg="en"><div class="cols"><div><h2>List it in English</h2><p class="lead">Any shop, stall, café or place to stay on Soi 95/1 and the streets around it. It costs nothing. Use the same form to correct a listing.</p><form class="f" data-list="en" style="margin-top:26px"><label>Business name<input name="name" id="e-name" required></label><label>Address<small>House number and soi</small><input name="address" id="e-address" required></label><label>Opening hours<small>For example, Mon to Sat 9:00 to 18:00</small><input name="hours" id="e-hours"></label><label>Phone<input name="phone" id="e-phone" type="tel"></label><label>Anything else<textarea name="note" id="e-note"></textarea></label><button class="btn" type="submit">Prepare the message</button></form></div><div><h2>What happens next</h2><ol class="how"><li><h3>We check it</h3><p>We look up the listing or walk over.</p></li><li><h3>It goes up for free</h3><p>No fee and no ranking. Doors on the lane are listed in the order you walk past them.</p></li><li><h3>You can change it</h3><p>New hours, a new number or closing for good: tell us and we fix the page.</p></li></ol></div></div></div></div></section>
<section class="sec" id="ready" tabindex="-1" hidden><div class="in"><h2><span class="lg" data-lg="th" lang="th">ข้อความพร้อมแล้ว</span> <span class="lg" data-lg="en">Your message is ready</span></h2><p class="lead lg" data-lg="th" lang="th">ข้อความนี้ยังไม่ได้ส่ง กดเปิดในแอปข้อความ หรือคัดลอกแล้วส่ง SMS มาที่ <strong>063 187 9655</strong> (72 House &amp; Cafe) หรือแวะมาให้เราดูที่ร้าน บ้านเลขที่ 72 ก็ได้ เปิดจันทร์-เสาร์ 9.00-18.00 น.</p><p class="lead lg" data-lg="en">Nothing has been sent yet. Open it in your messages app, or copy it and text it to 72 House &amp; Cafe on <strong>063 187 9655</strong>. You can also show it at the counter at No. 72, Mon to Sat 9:00 to 18:00.</p><pre class="out" id="msg" style="margin-top:18px"></pre><p class="acts" style="margin-top:16px;max-width:none"><a class="btn" id="sms" href="sms:+66631879655"><span lang="th">เปิดในแอปข้อความ</span> &nbsp;/ Open in Messages</a><button class="btn lt" type="button" data-copy="msg"><span lang="th">คัดลอก</span> &nbsp;/ Copy</button></p></div></section>'''
NEED = '''<dl class="facts"><div><dt>Breakfast</dt><dd>Lung Pin and Bang Chak Market, both from 6:00</dd></div><div><dt>After 21:00</dt><dd>Saep Nua Udon to 21:30, Jae Jiab to 22:00 and Jae Muay to 22:30</dd></div><div><dt>A big table</dt><dd>Rosdee. Call 02 331 1375 first</dd></div><div><dt>Vegetarian</dt><dd>We have not confirmed a vegetarian kitchen here. In the market, ask for <span lang="th">ไม่ใส่เนื้อสัตว์</span> (mai sai nuea sat), no meat. Fish sauce is common, so say <span lang="th">กินเจ</span> (gin jay) if you eat no animal products</dd></div><div><dt>Halal</dt><dd>None confirmed on the soi. The soup shops cook with pork</dd></div></dl>'''
TH_ROWS = [
 ('95/1', 'ลุงปิ่นเกาเหลาเลือดหมู', 'เกาเหลาเลือดหมูร้านเช้า อยู่ต้นซอย ราคาส่วนใหญ่ไม่ถึง 100 บาท', 'อังคาร-อาทิตย์ 6.00-13.00 น.', 'S0'),
 ('95/1', 'เจ๊เจี๊ยบ เกาเหลาเลือดร้อน', 'เกาเหลาร้านเย็น มีข้าวหมูตุ๋นด้วย', 'จันทร์-เสาร์ 16.00-22.00 น.', 'S1'),
 ('2357', 'รสดี', 'เป็ดย่าง โกยซีหมี่ และอาหารไหหลำ ร้านใหญ่หัวมุมปากซอย โทร 02 331 1375', 'ทุกวัน Google บอก 8.00-21.00 น. วงในบอก 9.30-20.00 น.', 'rosdee'),
 ('55', 'กินมัทจะกันมั้ย', 'มัทฉะลาเต้ 109-179 บาท อยู่ในร้าน Namtal Beauty Studio โทร 098 904 4264', 'จันทร์ 10.00-19.30 น. อังคาร-ศุกร์ 7.30-19.30 น. เสาร์-อาทิตย์ 10.00-19.00 น.', 'asa-matcha'),
 ('72', '72 House & Cafe', 'กาแฟ มัทฉะ เบเกิล ที่นั่งโต๊ะยาว มี Wi-Fi รับเงินสด ร้านนี้ของเราเอง โทร 063 187 9655', 'จันทร์-เสาร์ 9.00-18.00 น.', '72-house'),
 ('120', 'ขนมจีนน้ำยาปูภูดิศ', 'ขนมจีนน้ำยาปู โทรถามก่อนว่านั่งกินที่ร้านได้ไหม 091 556 5222', 'ทุกวัน 10.00-19.00 น.', 'phudit'),
 ('ตลาด', 'ตลาดบางจาก', 'ของกินทำสด ผลไม้ ของสด อยู่ใกล้ซอย 95', 'ทุกวัน 6.00-21.00 น.', 'bang-chak-market'),
]
POSTS = {
'where-to-stay-bts-bang-chak': dict(title='Where to stay near BTS Bang Chak', desc='A quiet base on the Sukhumvit Line, compared honestly: who it suits, who should stay closer in, and what is on Soi 95/1.', next=('stay/', 'getting-here/', 'essentials/', 'food/'), body='''
<p>Bang Chak is where you stay when you want Bangkok without the hotel strip. It is station E10 on the BTS Sukhumvit Line, one stop after On Nut and one before Punnawithi. You sleep in a street where people live, and you take the train to the sights.</p>
<h2>It suits you if</h2>
<ul><li>you would rather pay for space than for a lobby</li><li>you like eating where the neighbours eat</li><li>you have work or friends at True Digital Park or Cloud 11, one stop away</li><li>you are travelling as a group and want one front door</li></ul>
<h2>Stay closer in if</h2>
<ul><li>this is a two-day first visit and the Grand Palace is the plan: it is the far side of the city from here</li><li>you want bars and late kitchens downstairs, since most places here close by nine</li><li>you need a hotel with a lift, a pool and a front desk</li></ul>
<h2>On Soi 95/1</h2>
<p>Three places to sleep are open now and a fourth is on the way, all in a lane you can walk in five minutes.</p>
<p><a href="{b}b/hostel-24/">Hostel 24 Backpackers</a> at No. 50 and <a href="{b}b/ajar-hostel/">AJAR Hostel</a> at No. 84 are the two hostels. Hostel 24 takes check-ins from 14:00 to 23:30 and asks for a cash deposit, so do not arrive on the last flight without telling them.</p>
<p><a href="{b}b/72-house/">72 House &amp; Cafe</a> at No. 72 is ours. It is a whole shophouse for up to 12, with a café on the ground floor and a grill on the roof. It has five floors and no lift, and we do not recommend it for small children. You can <a href="{b}b/72-house/">walk through it in 3D</a> before you decide.</p>
<p><a href="{b}b/thaithong-73/">Thaithong 73</a>, also ours, will take 8. It is not furnished yet, so what you can see now is a design preview.</p>
<h2>Check before you book anywhere here</h2>
<ul><li><strong>The soi number.</strong> 95 and 95/1 are two different lanes, side by side.</li><li><strong>Stairs.</strong> Shophouses are narrow and tall. Ask which floor you are on.</li><li><strong>The window.</strong> Some shophouse rooms have none. The photos will not always say so. Our room on floor 1.5 is one of them.</li></ul>'''),
'suvarnabhumi-to-soi-95-1': dict(title='From Suvarnabhumi Airport to Soi Sukhumvit 95/1', desc='Taxi, Grab or two trains: how to get from the airport to BTS Bang Chak, and which to pick with luggage, at night or on a budget.', next=('getting-here/', 'essentials/', 'stay/', 'map/'), body='''
<p>Soi 95/1 is on the airport side of Bangkok, about 15 km from Suvarnabhumi in a straight line. That makes it one of the easier parts of Sukhumvit to land in.</p>
<h2>Taxi: easiest with bags</h2>
<p>Go down to level 1 and take a ticket from the public taxi machine by gates 4 to 7. The ticket gives you a bay number. Ask for the meter. On top of it you pay a 50 baht airport fee and any expressway tolls, which the driver collects at the booth.</p>
<p>Show this:</p>
<div class="sign show"><p lang="th">กรุณาไปส่งที่ <span class="nb">ซอยสุขุมวิท 95/1</span><br>ใกล้บีทีเอสบางจาก <span class="nb">ทางออก 1</span><br>ปากซอยมีร้านรสดี</p></div>
<h2>Grab: easiest without Thai</h2>
<p>The price is fixed before you get in. Set the drop-off to the house number if you have one, or to Rosdee restaurant on the corner. Drivers know Soi 95/1 less well than they know the BTS station, so “BTS Bang Chak, exit 1” also works.</p>
<h2>Train: cheapest, and no traffic</h2>
<ol><li>Follow the signs down to the Airport Rail Link and ride to the last stop, Phaya Thai.</li><li>Walk up to the BTS and take the Sukhumvit Line heading east. Check that the train goes past On Nut.</li><li>Get off at Bang Chak (E10) and leave by exit 1.</li><li>Keep the road on your left for 60 metres and turn right just before the duck restaurant.</li></ol>
<p>It is a long way round, into the city and back out, but you never sit in a queue of cars.</p>
<h2>Which one?</h2>
<ul><li><strong>Two or more people with suitcases:</strong> taxi or Grab.</li><li><strong>Alone with a backpack at rush hour:</strong> train.</li><li><strong>Landing after about 23:00:</strong> taxi or Grab. The trains stop around midnight and you need two of them.</li><li><strong>Booked at Hostel 24:</strong> check-in stops at 23:30, so call 099 226 9178 before you fly if you land after about 21:00.</li></ul>
<h2>When you arrive</h2>
<p>The 7-Eleven between exit 1 and the soi is open all night for water, a SIM top-up and something hot. The pharmacy a few doors from the soi mouth is open 24 hours too. <a href="{b}essentials/">The rest of the first-hour list is here</a>.</p>'''),
'day-of-eating-soi-95-1': dict(title='A day of eating on Soi 95/1', desc='Pork soup at breakfast, crab curry at lunch, roast duck for dinner and late noodles, all a few minutes from BTS Bang Chak.', next=('food/', 'street-food/', 'map/', 'things-to-do/'), body='''
<p>You can eat from six in the morning to half past ten at night and never walk more than five minutes. Come on a weekday from Tuesday to Friday, when everything below is listed as open.</p>
<h2>Before 9:00, soup</h2>
<p>Start at <strong>Lung Pin</strong> (<span lang="th">ลุงปิ่นเกาเหลาเลือดหมู</span>), by the first doors of the soi. It is clear pork soup with greens, offal and blood tofu, with rice on the side. It opens at 6:00 and closes on Mondays. If offal is not your breakfast, <a href="{b}b/bang-chak-market/">Bang Chak Market</a> is two minutes away and opens at the same time.</p>
<h2>10:00, something cold</h2>
<p><a href="{b}b/asa-matcha/">Asa Matcha</a> is at No. 55, inside a beauty studio. <a href="{b}b/72-house/">72 House &amp; Cafe</a>, our own place, is a few doors on at No. 72 if you want coffee and a table to sit at. Bring cash.</p>
<h2>12:30, crab curry</h2>
<p>Walk in to No. 120. <a href="{b}b/phudit/">Phudit</a> serves khanom jeen, soft rice noodles under a ladle of curry, and the crab one is in the shop’s name. Call first on 091 556 5222. Wongnai files it under delivery kitchens, so it may be takeaway only.</p>
<h2>16:00, back to the market</h2>
<p>Fruit, fried things and som tam from <strong>Saep Nua Udon</strong> (<span lang="th">แซ่บนัวอุดร</span>), which runs from 11:00 to 21:30.</p>
<h2>18:30, duck</h2>
<p><a href="{b}b/rosdee/">Rosdee</a> on the corner is the one place here that suits a big table. Order the roast duck and share. Google says it closes at 21:00 and Wongnai says 20:00, so do not leave it late.</p>
<h2>After 21:00, noodles</h2>
<p><strong>Jae Jiab</strong> (<span lang="th">เจ๊เจี๊ยบ</span>) does evening soup on the soi until 22:00, and <strong>Jae Muay</strong> (<span lang="th">เจ๊หมวย</span>) on Soi 95 sells noodles until 22:30. After that, there is 7-Eleven.</p>'''),
}
