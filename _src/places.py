# Every business in the guide. Facts last checked 22 and 23 December 2026.
# no: house number for the plate.  m: metres on foot from BTS exit 1 (street geometry from OpenStreetMap; doors estimated from house numbers).
# hrs: {day 0=Mon: [[open, close], ...]} in decimal hours, used for "open now" and schema.
D7 = range(7)
def every(a, b, days=D7): return {d: [[a, b]] for d in days}
HOL72 = ['2026-12-21', '2026-12-22', '2026-12-23', '2026-12-24', '2026-12-25', '2026-12-31', '2027-01-01']  # its own Google Maps listing
G = lambda q: 'https://www.google.com/maps/search/?api=1&query=' + q.replace(' ', '+')

PLACES = [
 dict(slug='rosdee', name='Rosdee Restaurant', th='รสดี', type='Food', no='2357', m=60, street='corner', status='ok',
  what='Hainanese roast duck and stir-fried pork noodles', short='Roast duck, noodles and Hainanese dishes on the corner',
  more='The big restaurant on the far corner as you turn into the soi. Share half a roast duck, or order a plate of noodles if you are on your own. The car park entrance is on Soi 95/1.', dish='<span lang="th">เป็ดย่างครึ่งตัว</span>, half a roast duck; <span lang="th">เป็ดตุ๋นมะนาวดอง</span>, duck soup with pickled lime', price='Mostly under 100 baht a plate', note='Google Maps says 8:00 to 21:00, Wongnai says 9:30 to 20:00. We count it as open only when both agree.',
  addr='2357 Sukhumvit Rd, corner of Soi 95/1', phone='02 331 1375', hours='Daily 8:00 to 21:00 on Google Maps, 9:30 to 20:00 on Wongnai', hrs=every(9.5, 20), src='Google Maps and Wongnai', url=G('รสดี สุขุมวิท 95/1')),
 dict(slug='hostel-24', name='Hostel 24 Backpackers', th='', type='Stay', no='50', m=175, street='95/1', status='ok',
  what='Budget hostel', short='Dorm beds for people who only need to sleep',
  more='<strong>Landing after about 21:00?</strong> Check-in stops at 23:30, so call before you fly. There is another Hostel 24 at 63 Soi 93 with the same phone number, so check which address is on your booking. Trip.com lists a 300 baht cash deposit, so keep some notes on you.',
  addr='No. 50, Soi 95/1', phone='099 226 9178', hours='Check-in 14:00 to 23:30, check-out by 12:00', hrs=None, src='Trip.com and its Google Maps listing', url=G('Hostel 24 Backpackers Sukhumvit 95/1')),
 dict(slug='asa-matcha', name='Matcha by Asa Matcha', th='กินมัทจะกันมั้ย', type='Café', no='55', m=185, street='95/1', status='ok',
  what='Matcha drinks, desserts and bakes', short='Matcha bar inside a beauty studio',
  more='Look for Namtal Beauty Studio, the matcha counter is inside. Wongnai now lists it under a new Thai name that asks, roughly, “shall we have matcha?”', dish='Matcha lattes made with single teas such as Uji Hikari and Yame', price='Lattes 109 to 179 baht',
  addr='No. 55, Soi 95/1, inside Namtal Beauty Studio', phone='098 904 4264', hours='Mon 10:00 to 19:30, Tue to Fri 7:30 to 19:30, Sat and Sun 10:00 to 19:00',
  hrs={0: [[10, 19.5]], 1: [[7.5, 19.5]], 2: [[7.5, 19.5]], 3: [[7.5, 19.5]], 4: [[7.5, 19.5]], 5: [[10, 19]], 6: [[10, 19]]}, src='Wongnai', url=G('Asa Matcha Sukhumvit 95/1')),
 dict(slug='72-house', name='72 House & Cafe', th='', type='Café', both='Café|Stay', no='72', m=225, street='95/1', status='ok', own=True,
  what='Ground-floor café with four guest rooms above: a penthouse, two family rooms and a single', short='Café downstairs, four guest rooms above, rooftop on top',
  more='', addr='No. 72, Soi 95/1', phone='063 187 9655', hours='Café: Mon to Sat 9:00 to 18:00, closed Sun', hrs={**every(9, 18, range(6)), 'x': HOL72}, src='the owner', url='https://maps.google.com/?cid=4595746296937705468'),
 dict(slug='thaithong-73', name='Thaithong 73', th='', type='Stay', no='73', m=225, street='95/1', status='soon', own=True,
  what='Whole loft shophouse for groups, sleeps 8; run by the makers of this guide', short='A whole loft shophouse for up to 8, not furnished yet',
  more='', addr='No. 73, Soi 95/1', phone='', hours='Not open yet', hrs=None, src='the owner', url=''),
 dict(slug='ajar-hostel', name='AJAR Hostel', th='', type='Stay', no='84', m=250, street='95/1', status='ok',
  what='Hostel, about 3 minutes on foot to the BTS', short='Hostel a few doors past No. 72',
  more='A second hostel on the soi, a little further in. It sells dorm beds on Hostelworld, Agoda and Trip.com, and its Google Maps listing links to its Facebook page for questions.',
  addr='No. 84, Soi 95/1', phone='', hours='Ask the hostel for check-in times', hrs=None, src='its Google Maps listing', url=G('AJAR Hostel Sukhumvit 95/1')),
 dict(slug='phudit', name='Phudit', th='ขนมจีนน้ำยาปูภูดิศ', type='Food', no='120', m=310, street='95/1', status='ok',
  what='Khanom jeen rice noodles with crab and coconut curries', short='Rice noodles with crab curry',
  more='Khanom jeen is soft rice noodles with curry ladled over the top, eaten with raw vegetables. The crab one is in the shop’s name. <strong>Call before you walk over to eat in:</strong> Wongnai files it under delivery kitchens and it has no reviews there yet.', dish='<span lang="th">ขนมจีนน้ำยาปู</span>, rice noodles with crab curry', price='100 to 250 baht',
  addr='No. 120, Soi 95/1', phone='091 556 5222', hours='Daily 10:00 to 19:00', hrs=every(10, 19), src='Wongnai', url=G('ขนมจีนน้ำยาปูภูดิศ สุขุมวิท 95/1')),
 dict(slug='bang-chak-market', name='Bang Chak Market', th='ตลาดบางจาก', type='Street food', no='', m=170, street='near', status='ok',
  what="Cooked food, fruit and snacks; the neighbourhood's main market", short='The neighbourhood market, open all day',
  more='Breakfast stalls first, then curries over rice, fried chicken, fruit and som tam through to the evening. Bring cash and point at what looks good.',
  addr='By Soi 95, two or three minutes from BTS exit 1', phone='', hours='Daily 6:00 to 21:00, stalls keep their own hours', hrs=every(6, 21), src='its Google Maps listing', url=G('ตลาดบางจาก สุขุมวิท')),
 dict(slug='ta-lam', name='Southern Curry Ta Lam', th='แกงใต้ตาหลำ', type='Food', no='', m=None, street='95', status='unsure',
  what='Southern Thai curries over rice', short='Southern curry stall on Soi 95', more='Wongnai has a page for it but no hours, phone or reviews, and we have not been able to confirm that it still trades. Walk past before you plan a meal around it.',
  addr='Soi 95, on the corner of the first side lane', phone='', hours='Not confirmed', hrs=None, src='Wongnai', url=G('แกงใต้ตาหลำ สุขุมวิท 95')),
 dict(slug='ministry-of-roasters', name='Ministry of Roasters', th='กระทรวงการคั่ว', type='Café', no='', m=None, street='far', status='far',
  what='Coffee roaster and bakery', short='Coffee roaster at Sukhumvit 101/1, a ride away', more='Not on this soi. It is at the mouth of Sukhumvit 101/1, about 2 km south. Go by BTS to Punnawithi or take a motorbike taxi.',
  addr='1 Sukhumvit 101/1', phone='', hours='Daily 8:00 to 17:00', hrs=every(8, 17), src='its Google Maps listing', url=G('Ministry of Roasters Sukhumvit 101/1')),
 dict(slug='cheerio-piza', name='Cheerio Piza', th='', type='Food', no='73', m=None, street='95/1', status='closed',
  what='Pizza', short='Probably closed', more='Wongnai shows a notice that this shop may have closed, its last reviews are from 2024 and it is not on Google Maps. Do not make the trip for it.',
  addr='No. 73, Soi 95/1 (last known)', phone='', hours='', hrs=None, src='Wongnai', url=''),
 dict(slug='gelato-agency', name='Gelato Agency', th='', type='Café', no='', m=None, street='95', status='closed',
  what='Gelato churned at the bar, with Thai-dessert and fruit flavours', short='Closed for good', more='Google Maps marks this shop as permanently closed.',
  addr='2345 Soi Sukhumvit 95 (last known)', phone='', hours='', hrs=None, src='Google Maps', url=''),
 dict(slug='familymart', name='FamilyMart', th='แฟมิลี่มาร์ท', type='Essentials', no='', m=None, street='corner', status='closed',
  what='Convenience store', short='Closed, use 7-Eleven', more='The FamilyMart name left Thailand in 2023. The nearest convenience store is now the 7-Eleven between BTS exit 1 and the soi, open 24 hours.',
  addr='2363–2365 Sukhumvit Rd (last known)', phone='', hours='', hrs=None, src='news reports and Google Maps', url=''),
]

# Places without a page of their own. (name, thai, what, where, hours text, hrs)
ESSENTIALS = [
 ('Convenience store', '7-Eleven', 'เซเว่น สุขุมวิท 95', 'On Sukhumvit Road between BTS exit 1 and the mouth of Soi 95/1. SIM top-ups, snacks, toiletries, hot water for noodles.', '24 hours', every(0, 24)),
 ('Pharmacy', 'Bangkok Drugstore', 'ร้านยากรุงเทพ', '2369 Sukhumvit Road, a few doors from the soi mouth.', '24 hours', every(0, 24)),
 ('Cash', 'KBank and SCB machines', 'ตู้เอทีเอ็ม', 'By the soi mouth. Foreign cards pay a fee on every withdrawal, so take out enough at once.', '24 hours', every(0, 24)),
 ('Bank branch', 'Krungthai Bank', 'ธนาคารกรุงไทย', '2299 Sukhumvit Road, towards Soi 93.', 'Mon to Fri 8:30 to 16:00', every(8.5, 16, range(5))),
 ('Laundry', 'Code Clean', 'ร้านสะดวกซัก', 'Self-service washers and dryers on Soi 93.', '24 hours', every(0, 24)),
 ('Clinic', 'Kluaynamthai Clinic', 'คลินิกกล้วยน้ำไท', 'Soi 93, for coughs, cuts and stomach trouble. Call 1669 for an ambulance.', 'Mon to Fri 8:00 to 18:00, Sat and Sun 9:00 to 12:00', {**every(8, 18, range(5)), **every(9, 12, (5, 6))}),
]
STREET = [
 ('Lung Pin', 'ลุงปิ่นเกาเหลาเลือดหมู', 'Clear pork soup with offal and blood tofu, rice on the side. Mostly under 100 baht.', 'First doors of Soi 95/1', 'Tue to Sun 6:00 to 13:00', every(6, 13, range(1, 7))),
 ('Jae Jiab', 'เจ๊เจี๊ยบ เกาเหลาเลือดร้อน', 'The same kind of soup for the evening, plus braised pork on rice.', 'Soi 95/1, near the mouth', 'Mon to Sat 16:00 to 22:00', every(16, 22, range(6))),
 ('Non Noodles', '', 'Morning noodles, near No. 120.', 'No. 124/5, Soi 95/1', 'Daily 7:00 to 13:00', every(7, 13)),
 ('Saep Nua Udon', 'แซ่บนัวอุดร', 'Som tam, grilled chicken and sticky rice.', 'Bang Chak Market', 'Daily 11:00 to 21:30, later than the market itself', every(11, 21.5)),
 ('Jae Muay', 'เจ๊หมวย', 'Evening noodles, open after the market closes.', 'Soi 95', 'Daily 17:00 to 22:30', every(17, 22.5)),
]
CAFES = [
 ('Starbucks', '', 'The earliest coffee nearby.', '2329 Sukhumvit Road', 'Daily 6:30 to 21:00', every(6.5, 21)),
 ('U-Siam Coffee', '', 'Small neighbourhood café.', '55 Soi 97', 'Daily 9:00 to 17:30', every(9, 17.5)),
]
NEARFOOD = [
 ('Khao Soi Lam Duan', 'ข้าวซอยลำดวน', 'Northern curry noodles.', '25 Soi 97/1', 'Daily 8:00 to 18:00', every(8, 18)),
 ('Ror Ruea Bang Chak', 'ร.เรือ บางจาก', 'Boat noodles, small bowls.', 'Soi 97', 'Daily 11:00 to 21:00', every(11, 21)),
]
SHOPS = [
 ('Kingsman Barber', '', 'Cuts and shaves, by BTS exit 1.', '2377-79 Sukhumvit Road', 'Daily 10:00 to 20:00', every(10, 20)),
 ('Lanna Thai Massage', '', 'Late massage, across Sukhumvit Road.', 'Soi Sukhumvit 60', 'Daily 11:00 to 24:00', every(11, 24)),
 ('Newclean Laundry', '', 'Wash, dry and fold, if you would rather hand it over.', 'Soi 93', 'Daily 9:00 to 12:00 and 13:00 to 20:00', {d: [[9, 12], [13, 20]] for d in D7}),
 ('Jetts Fitness', '', '24-hour gym near the station.', 'Sukhumvit Road', '24 hours', every(0, 24)),
]
VISIT = [
 ('Cloud 11', 'คลาวด์ 11', 'Creative campus that opened in July 2026, with a public park on its fifth floor. Go for the park at sunset.', 'BTS Punnawithi, one stop, then about 6 minutes on foot', 'Daily 10:00 to 22:00', every(10, 22), 1),
 ('True Digital Park', 'ทรู ดิจิทัล พาร์ค', 'Mall and co-working beside the station, with the 101 food floors attached. The easy rainy-day plan.', 'BTS Punnawithi, one stop', 'Daily 10:00 to 22:00', every(10, 22), 1),
 ('Wat Dhammamongkol', 'วัดธรรมมงคล', 'Known for its tall chedi, which you can see from the trains.', 'Punnawithi Soi 20, taxi or motorbike', 'Daily 8:30 to 17:30', every(8.5, 17.5), 2),
 ('Wat Wachiratham Sathit', 'วัดวชิรธรรมสาธิต', 'A working neighbourhood temple. Cover shoulders and knees.', 'Sukhumvit 101/1, taxi or motorbike', 'Daily 6:00 to 18:00', every(6, 18), 2),
 ('Bang Kachao', 'บางกะเจ้า', 'The green bend of the river: raised cycle paths, a big park and, at weekends, Bang Nam Phueng floating market.', 'Taxi to Khlong Toei Nok pier or Wat Bang Na Nok pier, then a short ferry. It is across the river, so allow half a day.', 'Park daily 5:00 to 19:00, floating market Sat and Sun morning to mid-afternoon', every(5, 19), 3),
]
