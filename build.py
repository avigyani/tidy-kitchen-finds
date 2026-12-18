#!/usr/bin/env python3
import os, html, json
BASE="https://avigyani.com/tidy-kitchen-finds/"
OUT=os.path.dirname(os.path.abspath(__file__))
DISC="As an Amazon Associate I earn from qualifying purchases."
IMG=json.load(open(os.path.join(OUT,"images.json"))) if os.path.exists(os.path.join(OUT,"images.json")) else {}
# Short SEO <title> values (keyword first); H1s/content keep the full titles.
# Full rendered title = SEO_TITLES[slug] + " | Tidy Kitchen Finds" (<=60 chars).
SEO_TITLES={
 "index":"Kitchen Organization & Storage Ideas",
 "kitchen-organization-ideas":"Kitchen Organization Ideas That Work",
 "pantry-organization-storage":"Pantry Organization & Storage Ideas",
 "small-kitchen-storage-solutions":"Small Kitchen Storage Solutions",
 "under-sink-organization":"Under Sink Organization Ideas",
 "kitchen-gadgets-worth-having":"Kitchen Gadgets Worth Having",
 "fridge-freezer-organization":"Fridge & Freezer Organization Tips",
 "coffee-bar-ideas":"Coffee Bar Ideas at Home",
 "home-organization-hacks":"Home Organization Hacks That Work",
 "cleaning-reset-routines":"10-Minute Cleaning Reset Routine",
 "amazon-kitchen-finds":"Amazon Kitchen Finds Worth Buying",
}
def make_og(og_slug,title,img_key):
    """Write og/<og_slug>.svg: 1200x630 share image (hero photo as embedded
    JPEG data URI + title overlay). SVG is text, so it pushes via the GitHub
    connector and is permanently hosted; no expiring image host needed.
    NOTE: SVG og:image rendering varies by platform (Google/Pinterest may
    render it; WhatsApp/Facebook may not). If JPGs are uploaded to og/ later,
    point og:image at those instead."""
    import base64, io, textwrap
    data_uri=IMG.get(img_key,"")
    try:
        from PIL import Image
        raw=base64.b64decode(data_uri.split(",",1)[1])
        im=Image.open(io.BytesIO(raw)).convert("RGB")
        target=1200/630
        w,h=im.size
        if w/h>target:
            nw=int(h*target); x=(w-nw)//2; im=im.crop((x,0,x+nw,h))
        else:
            nh=int(w/target); y=(h-nh)//2; im=im.crop((0,y,w,y+nh))
        im=im.resize((1200,630),Image.LANCZOS)
        buf=io.BytesIO(); im.save(buf,"JPEG",quality=70,optimize=True)
        data_uri="data:image/jpeg;base64,"+base64.b64encode(buf.getvalue()).decode()
    except Exception:
        pass  # fall back to embedding the original data URI as-is
    lines=textwrap.wrap(title,width=30)[:3]
    tspans="".join(f'<tspan x="64" dy="{0 if i==0 else 72}">{esc(l)}</tspan>' for i,l in enumerate(lines))
    y0=630-64-(len(lines)-1)*72
    svg=(f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630" viewBox="0 0 1200 630">'
         f'<title>{esc(title)} | Tidy Kitchen Finds</title>'
         f'<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1">'
         f'<stop offset="0.35" stop-color="#000" stop-opacity="0"/>'
         f'<stop offset="1" stop-color="#000" stop-opacity="0.78"/></linearGradient></defs>'
         f'<image href="{data_uri}" x="0" y="0" width="1200" height="630" preserveAspectRatio="xMidYMid slice"/>'
         f'<rect x="0" y="0" width="1200" height="630" fill="url(#g)"/>'
         f'<text x="64" y="84" font-family="Georgia,serif" font-size="34" font-weight="bold" fill="#fff">Tidy Kitchen Finds</text>'
         f'<text x="64" y="{y0}" font-family="Georgia,serif" font-size="62" font-weight="bold" fill="#fff">{tspans}</text></svg>')
    os.makedirs(os.path.join(OUT,"og"),exist_ok=True)
    open(os.path.join(OUT,"og",og_slug+".svg"),"w").write(svg)
# slug,title,desc,emoji,intro,products[(name,why,lookfor)],tips,faq[(q,a)]
PAGES=[
("kitchen-organization-ideas","Kitchen Organization Ideas That Actually Stay Tidy","Practical kitchen organization ideas: drawer dividers, cabinet shelves, turntables and countertop storage that keep a busy kitchen calm.","🧺",
"A tidy kitchen is not about owning less of everything — it is about giving every everyday item one obvious home. Start with the zones you touch most: the utensil drawer, the cabinet under the stove, and the counter where keys and mail land. The ideas below are the small, boring changes that make cooking faster and cleanup shorter, because nothing has to be hunted for or stacked twice.",
[("Adjustable drawer dividers","Cutlery, utensils and gadgets stop sliding into one pile, and you can see every tool at a glance.","Spring-loaded or expandable dividers that fit your drawer depth; bamboo or sturdy plastic that wipes clean."),
("Stackable shelf risers","Risers use the empty air above plates and mugs, roughly doubling a cabinet shelf without a remodel.","Two heights if possible, non-slip feet, and a width that leaves room to reach the back."),
("Lazy Susan turntables","Deep cabinets and corner shelves become reachable with one spin instead of unloading the front row.","Raised edge to stop bottles tipping, smooth ball-bearing spin, sizes for oils and for cans."),
("Clear storage bins with handles","Grouping snacks, packets and baking supplies in pull-out bins turns a shelf into drawers you can carry.","Straight sides for stacking, cut-out handles, and a size you can lift when full."),
("Over-cabinet-door racks","The inside of a cabinet door is free vertical space for wraps, lids and cleaning bottles.","Padded hooks that do not scratch paint and a depth that still lets the door close."),
("Countertop utensil crock with divider","Daily tools stand upright by the stove, freeing a whole drawer for everything else.","Heavy base so it does not tip, divider sections, wide mouth for easy cleaning.")],
["Measure drawer and cabinet interiors before buying anything — depth matters more than width.","Organize by how often you use things: daily items at hand height, party gear up high.","Leave one empty basket for odds and ends so clutter has a legal place to land."],
[("Where should I start organizing my kitchen?","Start with the drawer or cabinet that annoys you daily. One finished zone motivates the next, and you learn your measurements before spending on the whole kitchen."),
("Do I need matching containers for a tidy kitchen?","No. Matching looks nice in photos, but function comes first: clear, stackable and the right size beats a pretty set that wastes space."),
("How do I keep it tidy after organizing?","Give every item a home and label shared spaces. A five-minute reset after dinner keeps zones from drifting back into piles."),
("What is the cheapest high-impact change?","Drawer dividers and one turntable for oils and sauces usually change daily cooking more than any big purchase.")]),
("pantry-organization-storage","Pantry Organization & Storage: See Everything You Own","Pantry organization with clear airtight containers, labels, turntables and shelf risers so dry goods stay visible, fresh and easy to reach.","🫙",
"Most pantry waste happens because food hides behind other food. Clear containers, labels and risers fix that: you can see what you have, notice what is running low, and stop buying a third bag of rice. Decant only the staples you use weekly — flour, rice, pasta, lentils, snacks — and keep the rest in original packaging inside labeled bins.",
[("Airtight clear container set","Flour, rice and pasta stay fresh and visible, and square shapes stack without wasted corners.","Airtight silicone seal, stackable lids, sizes matched to a full bag so leftovers are not orphaned."),
("Pantry labels","Labels mean everyone in the house puts things back in the right place, not just you.","Waterproof, removable labels; include blank ones and a marker for odd items."),
("Can organizer rack","Cans roll forward in date order instead of hiding in a dark back row.","Adjustable dividers for different can sizes and a sturdy frame that does not wobble."),
("Turntable for sauces and oils","One spin brings the back bottle to the front; leaks stay on the tray, not the shelf.","Raised rim, easy-clean surface, diameter that fits your shelf depth."),
("Shelf risers for cans and jars","Two visible rows beat one deep row you have to dig through.","Tiered or flat risers with non-slip feet; measure shelf height first."),
("Basket bins for packets and snacks","Packets, bars and sachets corral into one grab-and-go bin instead of scattering.","Handles, straight sides, and a size that fits your shelf like a drawer.")],
["Put new stock behind old stock so older food gets used first.","Keep a small 'use first' basket for opened packets and near-date items.","Decant in small batches; a half-empty giant container wastes more space than the bag did."],
[("Should I decant everything into containers?","No — decant weekly staples only. Rarely used items keep better, with dates visible, in their original packaging inside a labeled bin."),
("How do I stop pantry moths and stale flour?","Airtight seals, clean shelves before restocking, and using older stock first. Freeze new flour briefly if your area is prone to pantry pests."),
("What size containers do I need?","Match containers to a full retail bag of what you buy, so a new bag empties completely into one container."),
("Labels or no labels?","Labels, especially in shared homes. They are the difference between a system and a one-week tidy spell.")]),
("small-kitchen-storage-solutions","Small Kitchen Storage Solutions for Tiny Spaces","Storage ideas for small kitchens and apartments: vertical racks, over-door organisers, magnetic strips and compact gadgets that earn their space.","🏠",
"In a small kitchen, storage is a design problem, not a shopping problem. Walls, door backs, the side of the fridge and the air above counters are all usable. The rule for every new item is simple: it must do two jobs, fold away, or replace something bigger. These are the solutions that pass that test in real apartment kitchens.",
[("Over-the-door pantry rack","Spices, wraps and snacks move onto a door you already have, freeing a full cabinet.","Adjustable baskets, padded hooks, and a depth your door can still close with."),
("Magnetic knife strip","Knives live safely on the wall instead of in a block eating counter space.","Strong magnets, length for your full set, mounting that suits tile or drywall."),
("Magnetic spice jars for the fridge side","A whole spice collection on the fridge side, visible while you cook.","Airtight lids, labels, magnets strong enough for a full jar."),
("Folding dish rack","Dishes dry over the sink or on a mat, then the rack folds flat into a drawer.","Rust-resistant frame and a size that fits your sink or counter."),
("Nesting mixing bowls and measuring sets","Bowls, colander and measures nest into one stack instead of five separate piles.","Non-slip bases, clear size markings, lids if you store leftovers in them."),
("Rolling slim cart","The gap beside the fridge becomes pull-out storage for oils, cans and cleaning gear.","Slim width measured to your gap, locking wheels, raised edges.")],
["Measure the gap beside the fridge and above cabinets — slim carts and baskets fit surprising spaces.","Hang what you can: mugs, utensils and pans on rails free drawers instantly.","One in, one out: a new gadget must replace something or it does not come home."],
[("How do I organize a kitchen with almost no cabinets?","Go vertical and use doors: over-door racks, wall rails, magnetic strips and a slim rolling cart create storage without furniture."),
("Are multi-use gadgets worth it?","Yes, if you truly use both functions weekly. A gadget that does three jobs badly is worse than one that does one job well."),
("Where do small appliances go?","Keep the one you use daily out; store the rest high or in a closet. Counter space is prep space first."),
("What should I declutter first?","Duplicates: second peelers, extra mugs, containers without lids. Small kitchens cannot afford spares of everything.")]),
("under-sink-organization","Under Sink Organization That Fits Around the Pipes","Under sink organiser ideas: two-tier sliding racks, cleaning supply storage and pull-out baskets for kitchen and bathroom cabinets.","🚰",
"The under-sink cabinet is where cleaning supplies go to be forgotten — dark, damp and blocked by pipes. A two-tier sliding rack changes it completely: bottles stand upright, the back row slides to you, and a leak is visible instead of soaking into cardboard. Measure the pipe position first; that one measurement decides which organiser fits.",
[("Two-tier sliding under-sink rack","Top tier for sponges and brushes, bottom tier for bottles, both sliding out to you.","Adjustable height or L-shaped design that clears pipes; rust-resistant coating."),
("Pull-out basket drawer","Heavy bottles and refills glide out instead of being dragged across the cabinet floor.","Ball-bearing slides, solid base to catch drips, width matched to your cabinet."),
("Cleaning supply caddy","Everything for a quick clean travels in one handled caddy, room to room.","Handle that folds, compartments for bottles and cloths, easy-rinse plastic."),
("Stackable clear bins","Spare sponges, gloves and trash bags stay dry, visible and off the cabinet floor.","Lids to keep damp out, straight sides for stacking."),
("Cabinet-door towel bar","Dish towels dry inside the door instead of draping over the oven handle.","Over-door hooks with padding; check the door still closes fully."),
("Leak mat or tray","A waterproof tray under bottles catches drips before they warp the cabinet base.","Raised edges and a size that covers the cabinet floor.")],
["Measure pipe height and position before ordering — it is the number one reason organisers get returned.","Keep only kitchen cleaning supplies under the kitchen sink; bathroom stock lives in the bathroom.","Check for slow leaks monthly; an organised cabinet makes drips obvious early."],
[("Why won't standard organisers fit my sink cabinet?","Pipes. Choose adjustable-height or L-shaped two-tier racks designed to wrap around plumbing, and measure first."),
("Is it safe to store cleaning products under the sink?","Yes for adults, but use a child lock if small children visit, and never store food or pet food beside chemicals."),
("How do I stop the damp smell?","Fix leaks, add a waterproof tray, keep a small gap for airflow, and store sponges dry in the caddy, not wet in the cabinet."),
("Bathroom under-sink too?","The same two-tier rack works there for toiletries and spare rolls — measure that cabinet separately.")]),
("kitchen-gadgets-worth-having","Kitchen Gadgets Worth Having (and the Ones to Skip)","Useful kitchen gadgets that save time and space: choppers, peelers, measuring tools and multi-use everyday helpers worth drawer space.","🔪",
"Most gadgets are used twice and stored forever. The ones below earn their drawer space because they speed up a job you do every week: chopping onions, sealing leftovers, measuring accurately, peeling without waste. Buy for your actual cooking, not for a recipe you might make once — and prefer tools that wash easily, because a gadget that is annoying to clean will not be used.",
[("Multi-blade vegetable chopper","Onions, peppers and salads diced evenly in seconds, with less knife work on busy nights.","Interchangeable blades, a container that catches the chop, parts that rinse clean fast."),
("Silicone stretch lids","Reusable covers seal bowls and half-cut fruit without plastic wrap waste.","Assorted sizes, food-grade silicone, a grip tab for removal."),
("Nesting measuring cups and spoons","Accurate baking measures that nest into one small stack with a leveler included.","Clear markings that will not wash off, magnetic or ring storage."),
("Y-peeler with a comfortable grip","Faster, thinner peeling than a straight peeler, with less waste on vegetables.","Sharp stainless blade, non-slip handle, dishwasher-safe if you will not hand-wash."),
("Digital kitchen scale","Baking and portioning become repeatable; grams beat cup guesses for flour.","Tare function, gram and ounce modes, a flat easy-clean platform."),
("Jar opener with grip pads","Stubborn lids open without towels, knives or asking for help.","Multiple grip sizes and a shape that stores flat in a drawer.")],
["If a gadget has more than three parts to wash, be honest about whether you will wash them.","Buy the version with replaceable blades or parts when you can; it lasts years longer.","Store gadgets where the job happens: peeler near the bin, scale near flour."],
[("Which gadget should a beginner buy first?","A good peeler, measuring set and a scale cover most daily cooking. Add a chopper when onion-heavy cooking becomes routine."),
("Are expensive gadgets better?","Not always. Pay for blade quality, seals and washability; skip paying for novelty shapes."),
("How do I avoid gadget clutter?","One in, one out, and a 30-day test: if you have not used it in a month of normal cooking, it goes."),
("Electric or manual?","Manual for small daily jobs — no cord, no charging, faster cleanup. Electric only for volume you repeat weekly.")]),
("fridge-freezer-organization","Fridge & Freezer Organization to Cut Food Waste","Fridge organiser bins, egg holders, produce savers and freezer storage ideas that keep food visible and reduce waste.","🧊",
"Food waste is usually a visibility problem: leftovers slide to the back, herbs wilt in a bag, and three open jars of the same sauce accumulate. Clear bins, a leftovers zone at eye level, and produce containers with airflow fix most of it. The goal is a fridge you can scan in five seconds and a freezer where nothing becomes an unlabelled ice block.",
[("Clear fridge bins with handles","Group drinks, yogurts and leftovers so a whole category pulls out like a drawer.","Straight sides, handles, sizes that fit your shelf depth without blocking airflow."),
("Produce saver containers","Ventilated boxes with a tray keep berries and greens fresher for longer.","Adjustable vents, drainage tray, stackable lids."),
("Stackable egg holder","Eggs protected and visible, and the flimsy carton leaves the fridge.","Lid for stacking, capacity matched to how many eggs you buy."),
("Turntable for jars and sauces","No more duplicate open jars — one spin shows everything you have.","Raised edge, fits shelf depth, easy to wipe after drips."),
("Freezer storage bins","Upright frozen bags file like books instead of piling into an avalanche.","Open-top bins sized to your freezer, labels for categories."),
("Reusable freezer bags","Flat-freezing soups and marinades saves space and thaws faster.","Leak-proof seal, stand-up base, write-on label area.")],
["Keep a labelled 'eat first' bin at eye level for leftovers and open items.","Freeze in flat, labelled portions with the date — future you will say thank you.","Do not overpack: cold air needs to circulate, and a stuffed fridge hides food."],
[("How long do leftovers keep in the fridge?","Most cooked leftovers are best within three to four days. When in doubt, freeze portions on day one instead."),
("Do produce containers really help?","Ventilation and keeping produce dry does extend freshness for berries and greens, especially versus sealed bags."),
("How do I organize a chest freezer?","Bins by category, a list on the lid, and new items underneath so older food surfaces first."),
("What temperature should my fridge be?","Around 37°F (3°C) for the fridge and 0°F (-18°C) for the freezer keeps food safe without freezing salads.")]),
("coffee-bar-ideas","Coffee Bar Ideas at Home: A Calm Counter Corner","Home coffee bar setup ideas: mug racks, syrup organisers, countertop stations and cosy kitchen corners for slow mornings.","☕",
"A coffee bar is just a tray, a machine and everything for one good cup within arm's reach. Done well, it ends the morning hunt for filters, sugar and the good mug — and it turns a dead counter corner into the calmest spot in the kitchen. Keep it small: if it needs its own furniture, it is a café, not a corner.",
[("Countertop tray or riser station","A tray defines the zone and catches drips; a riser adds a second level for mugs.","Water-resistant surface, raised edge, size that leaves prep space free."),
("Mug rack or under-cabinet hooks","Everyday mugs hang visibly instead of stacking in a cabinet you open half-asleep.","Sturdy hooks, spacing for large mugs, mounting that suits your cabinet."),
("Syrup and bottle organiser","Flavor syrups and honey stand in one row instead of wandering the pantry.","Tiered or rotating design, wipe-clean base for sticky drips."),
("Airtight coffee canister","Beans stay fresher away from light and air, with a scoop that lives inside.","Airtight seal, opaque body, capacity for your usual bag size."),
("Small knock box or grounds container","Espresso pucks and grounds have one tidy home instead of the sink.","Removable bar, non-slip base, easy-rinse interior."),
("Drawer organiser for pods and filters","Pods, filters and tea file neatly in the drawer under the machine.","Divided sections sized to your pods; measure drawer height first.")],
["Keep only daily coffee gear out; the rest belongs in a cabinet, not on display.","A small mat under the machine catches drips and makes the corner easy to wipe.","Put the water source in the plan — filling a tank across the room gets old fast."],
[("How much counter space does a coffee bar need?","About two feet of counter fits a machine, tray and mug storage comfortably. A riser helps if space is tight."),
("How should I store coffee beans?","Airtight, opaque, away from heat — and buy amounts you finish within a few weeks for best flavor."),
("Can renters set one up without drilling?","Yes: trays, risers and freestanding mug trees need no screws and move with you."),
("How do I keep it from looking cluttered?","One tray, matching canisters, and a strict rule that only coffee items live in the zone.")]),
("home-organization-hacks","Home Organization Hacks for Closets, Entryways & Laundry","Whole-home organisation hacks: closet storage, entryway drop zones, laundry room and bathroom storage ideas that stick.","🧺",
"Home organisation fails when it depends on motivation. It works when the easy place to put something is also the right place: keys land in a tray by the door, laundry sorts itself into divided hampers, sweaters stack between dividers instead of toppling. These are the low-effort systems that survive real life, guests and busy weeks.",
[("Clear closet shelf dividers","Sweater and linen stacks stay upright and separated instead of merging into one pile.","Clip-on or slide-on fit for your shelf thickness, clear so clothes stay visible."),
("Entryway drop-zone baskets","Keys, mail, chargers and sunglasses land in one basket, not five surfaces.","Sturdy handles, a size that fits your console or shelf, easy to empty weekly."),
("Wall-mounted mop and broom holder","Cleaning tools hang in the laundry or garage instead of leaning and falling.","Grips that fit varied handle sizes, screws or strong adhesive for your wall."),
("Divided laundry hamper","Lights, darks and delicates sort as you go, so laundry day starts half done.","Removable bags, a frame that fits your space, labels you can read at a glance."),
("Cable management box","Chargers and power strips disappear into one ventilated box on desk or counter.","Ventilation slots, cable exits on both sides, size for your strip."),
("Linen closet baskets with labels","Towels, sheets and guest supplies each get a labelled home anyone can follow.","Handles, breathable material, label holders on the front.")],
["Put storage where the mess happens, not where it looks best in a photo.","Label shared systems; unlabeled baskets become mystery boxes within a month.","Review one zone per season and donate what you did not touch."],
[("Where do I start with a messy home?","The entryway. It is small, visible daily, and a working drop zone stops clutter spreading to every room."),
("How many baskets do I actually need?","Fewer than you think. Sort first, then buy containers for what remains — never the reverse."),
("How do I get family to follow the system?","Make the right place the easy place, label it, and keep categories broad so putting away takes seconds."),
("What is the one-in-one-out rule?","For every new item in a category, one leaves. It caps closet and kitchen growth without big purges.")]),
("cleaning-reset-routines","Cleaning & Reset Routines: The 10-Minute Sunday Reset","Sunday reset and cleaning routine ideas: caddies, refillable bottles, microfibre storage and tidy-home habits that take minutes.","🧽",
"A reset routine is not deep cleaning. It is the short, repeatable pass that returns a home to baseline: surfaces clear, sink empty, laundry moving, trash out. Ten focused minutes with a stocked caddy beats an occasional three-hour blitz, because the mess never gets old enough to feel overwhelming. Build the kit once and the routine runs itself.",
[("Portable cleaning caddy","All supplies travel together, so starting takes seconds instead of a scavenger hunt.","Handle, compartments for bottles and cloths, easy-rinse plastic."),
("Refillable spray bottles with labels","One all-purpose cleaner, clearly labelled, replaces a shelf of half-used bottles.","Adjustable nozzle, chemical-resistant plastic, waterproof labels."),
("Microfibre cloth pack","Color-coded cloths for kitchen, bathroom and glass stop cross-contamination.","Lint-free weave, enough cloths to wash weekly without running out."),
("Sink caddy for sponge and brush","Sponges dry upright instead of sitting in sink water growing smells.","Drainage holes, suction or over-faucet mount, room for soap."),
("Small countertop trash bin","Coffee grounds, tea bags and scraps have a home that is not the sink.","Lid to contain smells, liner size you can actually buy refills for."),
("Refillable soap and lotion dispensers","Counters look calm and uniform, and bulk refills cost less than new bottles.","Pump that does not clog, wide mouth for refilling, waterproof label.")],
["Set a timer for ten minutes; stopping on time is what makes the routine repeatable.","Reset in the same order every time — surfaces, sink, floors, trash — so nothing needs deciding.","Restock the caddy during the reset, not when you next need it."],
[("What is a Sunday reset?","A short weekly routine that returns the home to baseline: clear surfaces, empty sink, laundry started, trash out, supplies restocked."),
("How long should it take?","Ten to twenty minutes for most homes once systems exist. If it takes an hour, the storage — not you — needs fixing."),
("Which cleaners do I actually need?","An all-purpose cleaner, a bathroom cleaner, dish soap and glass cleaner cover nearly everything."),
("How do I make it a habit?","Same time, same playlist, same order. Attach it to something you already do, like Sunday coffee.")]),
("amazon-kitchen-finds","Amazon Kitchen Finds People Actually Use Every Day","Everyday kitchen and home finds: storage, gadgets and organisation products that earn their space in real kitchens.","🛒",
"This is the short list: the storage and gadget types that show up again and again in tidy real kitchens, not just in photos. Each pick solves a daily friction — the drawer pile-up, the hidden leftovers, the cabinet avalanche. Read the full guides linked from each item for sizing tips before you buy, because the right size is the difference between a find and a return.",
[("Two-tier under-sink organiser","The single most-returned-to organiser type: bottles upright, back row reachable.","Adjustable or L-shaped to clear pipes; measure first. See our under-sink guide."),
("Clear airtight pantry containers","Visible staples, fresher flour, no duplicate bags. The pantry upgrade that sticks.","Square, stackable, sized to a full bag. See our pantry guide."),
("Adjustable drawer dividers","Five minutes to install, years of drawers that open without a rummage.","Expandable fit, wipe-clean material. See our kitchen organization guide."),
("Fridge bins with handles","Categories pull out like drawers; leftovers stop disappearing.","Straight sides, shelf-depth fit. See our fridge guide."),
("Vegetable chopper","Weeknight prep speed for onions and peppers, with even cuts.","Interchangeable blades, easy-rinse parts. See our gadgets guide."),
("Lazy Susan turntables","Deep cabinets and sauce collections become one-spin reachable.","Raised edge, smooth spin. See our cabinet tips in the organization guide.")],
["Measure before ordering — most returns are size mistakes, not quality problems.","Check recent reviews for the exact size you are buying, not just the headline rating.","Buy one category at a time and live with it a week before expanding the system."],
[("Are these products sponsored?","No. We recommend product types we would buy for a small kitchen, and we earn a commission if you purchase through our links at no extra cost to you."),
("Why are there no prices listed?","Prices on Amazon change often, and Amazon requires prices to come from their own listings. Tap through to see the current price."),
("What if something does not fit?","Measure first using our guides, and check the return policy on the listing before ordering larger organisers."),
("Do you test every product?","We research product types, sizing and owner feedback carefully and update guides as better options appear.")]),
]
CSS="""*{box-sizing:border-box}body{margin:0;font-family:'Helvetica Neue',Helvetica,Arial,sans-serif;color:#1a1a1a;background:#fff;line-height:1.65;-webkit-font-smoothing:antialiased}
a{color:#1a1a1a}img{max-width:100%;height:auto;display:block}
.topbar{background:#111;color:#fff;text-align:center;font-size:.72rem;letter-spacing:.18em;text-transform:uppercase;padding:8px 16px}
header{position:sticky;top:0;z-index:20;background:rgba(255,255,255,.97);border-bottom:1px solid #e5e5e5}
.hwrap{max-width:1200px;margin:0 auto;padding:18px 24px 14px;text-align:center}
.brand{font-family:Georgia,'Times New Roman',serif;font-size:2rem;font-weight:700;letter-spacing:-.02em;color:#111;text-decoration:none}
.brand em{font-style:italic;font-weight:400}
.tagline{font-size:.72rem;letter-spacing:.22em;text-transform:uppercase;color:#595959;margin-top:2px}
nav{border-top:1px solid #eee;margin-top:14px;padding-top:12px;display:flex;flex-wrap:wrap;justify-content:center;gap:8px 28px}
nav a{color:#333;text-decoration:none;font-size:.8rem;font-weight:600;letter-spacing:.12em;text-transform:uppercase}
nav a:hover{color:#b23a2e}
main{max-width:1200px;margin:0 auto;padding:40px 24px 72px}
.narrow{max-width:760px;margin:0 auto}
h1,h2,h3{font-family:Georgia,'Times New Roman',serif;color:#111;line-height:1.18;font-weight:700}
h1{font-size:2.7rem;letter-spacing:-.02em;margin:.35em 0}
h2{font-size:1.7rem;margin:2.4em 0 .7em;padding-top:1.1em;border-top:2px solid #111}
.kicker{font-size:.72rem;font-weight:700;letter-spacing:.22em;text-transform:uppercase;color:#b23a2e;margin:0}
.lede{font-size:1.25rem;line-height:1.55;color:#444;font-family:Georgia,serif}
.disclosure{font-size:.85rem;color:#666;border-top:1px solid #e5e5e5;border-bottom:1px solid #e5e5e5;padding:12px 0;margin:24px 0}
.hero{margin:28px 0}.hero img{width:100%;aspect-ratio:16/9;object-fit:cover}
.hero figcaption{font-size:.8rem;color:#595959;padding-top:8px}
.catstrip{display:flex;flex-wrap:wrap;gap:10px;justify-content:center;margin:28px 0 8px}
.catstrip a{border:1px solid #111;border-radius:999px;padding:8px 18px;text-decoration:none;font-size:.78rem;font-weight:600;letter-spacing:.1em;text-transform:uppercase}
.catstrip a:hover{background:#111;color:#fff}
.feature{display:grid;grid-template-columns:1.5fr 1fr;gap:36px;align-items:center;margin:36px 0 8px}
.feature img{width:100%;aspect-ratio:4/3;object-fit:cover}
.feature h2{border:0;padding:0;margin:.3em 0;font-size:2.1rem}
.feature a{text-decoration:none}.feature p{color:#555}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:36px 28px;margin-top:28px}
.gcard a{text-decoration:none}.gcard img{width:100%;aspect-ratio:4/3;object-fit:cover}
.gcard .cat{font-size:.68rem;font-weight:700;letter-spacing:.2em;text-transform:uppercase;color:#b23a2e;margin:14px 0 4px}
.gcard h3{margin:0 0 6px;font-size:1.3rem}.gcard p{color:#666;font-size:.95rem;margin:0}
.gcard:hover h3{text-decoration:underline;text-underline-offset:4px}
.shopgrid{display:grid;grid-template-columns:repeat(2,1fr);gap:28px;margin:28px 0}
a.card{display:flex;flex-direction:column;text-decoration:none;color:inherit;border:1px solid #e5e5e5;padding:26px;transition:border-color .15s,box-shadow .15s;background:#fff}
a.card:hover{border-color:#111;box-shadow:0 12px 32px rgba(0,0,0,.08)}
a.card img{width:calc(100% + 52px);max-width:none;margin:-26px -26px 18px;aspect-ratio:4/3;object-fit:cover;display:block}
a.card .num{font-family:Georgia,serif;font-style:italic;color:#b23a2e;font-size:1.1rem}
a.card h3{font-size:1.45rem;margin:.35em 0 .4em}
a.card p{color:#555;margin:.4em 0}
.look{font-size:.92rem;border-top:1px solid #eee;padding-top:12px}
.btn{margin-top:auto;padding-top:16px;font-size:.8rem;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:#b23a2e}
.btn:after{content:" →"}
.crumb{font-size:.75rem;letter-spacing:.14em;text-transform:uppercase;color:#595959}.crumb a{color:#595959;text-decoration:none}
ul{padding-left:1.2em}li{margin:.5em 0}
.faq h3{font-size:1.2rem;margin:1.6em 0 .3em}.faq p{color:#444;margin:0}
.keep{display:grid;grid-template-columns:repeat(2,1fr);gap:20px 28px}
.keep a{text-decoration:none;font-family:Georgia,serif;font-size:1.1rem;border-top:1px solid #e5e5e5;padding-top:14px}
.keep a:hover{text-decoration:underline;text-underline-offset:4px}
footer{background:#111;color:#ccc;margin-top:72px}
.fwrap{max-width:1200px;margin:0 auto;padding:48px 24px;text-align:center}
footer .brand{color:#fff;font-size:1.6rem}
footer nav{border:0}footer nav a{color:#ccc}
footer p{font-size:.85rem;color:#999}
@media(max-width:860px){.grid{grid-template-columns:repeat(2,1fr)}.feature{grid-template-columns:1fr}.shopgrid{grid-template-columns:1fr}h1{font-size:2.1rem}.brand{font-size:1.6rem}}
@media(max-width:540px){.grid{grid-template-columns:1fr}main{padding:28px 18px 56px}h1{font-size:1.85rem}.keep{grid-template-columns:1fr}}
"""
def esc(s): return html.escape(s,quote=True)
def page(slug,title,desc,body,schema,og_slug=None,og_alt=None):
    canon=BASE+(slug+".html" if slug else "")
    seo_title=SEO_TITLES.get(slug or "index",title)
    og_img=BASE+"og/"+(og_slug or slug or "index")+".svg"
    og_alt=og_alt or title
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><link rel="icon" type="image/svg+xml" href="favicon.svg"><link rel="apple-touch-icon" href="favicon.svg"><meta name="theme-color" content="#b23a2e">
<title>{esc(seo_title)} | Tidy Kitchen Finds</title><meta name="description" content="{esc(desc)}">
<meta name="robots" content="index, follow, max-image-preview:large"><link rel="canonical" href="{canon}">
<meta property="og:type" content="article"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canon}"><meta property="og:site_name" content="Tidy Kitchen Finds">
<meta property="og:image" content="{og_img}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{esc(og_alt)}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{esc(title)}"><meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{og_img}"><meta name="twitter:image:alt" content="{esc(og_alt)}">
<style>{CSS}</style><script type="application/ld+json">{json.dumps(schema)}</script><link rel="preconnect" href="https://static.cloudflareinsights.com"><!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "2b2821f9a88e46babf6dc936bd78f0c9"}}'></script><!-- End Cloudflare Web Analytics --></head>
<body><div class="topbar">Kitchen organization · Pantry storage · Small-space living</div><header><div class="hwrap"><a class="brand" href="./">Tidy Kitchen <em>Finds</em></a><div class="tagline">A calmer kitchen, one drawer at a time</div><nav>
<a href="./">Home</a><a href="kitchen-organization-ideas.html">Organize</a><a href="pantry-organization-storage.html">Pantry</a><a href="small-kitchen-storage-solutions.html">Small Kitchen</a><a href="kitchen-gadgets-worth-having.html">Gadgets</a><a href="amazon-kitchen-finds.html">Shop</a><a href="about.html">About</a></nav></div></header>
<main>{body}</main><footer><div class="fwrap"><a class="brand" href="./">Tidy Kitchen <em>Finds</em></a><nav><a href="about.html">About</a><a href="contact.html">Contact</a><a href="privacy-policy.html">Privacy Policy</a><a href="affiliate-disclosure.html">Affiliate Disclosure</a><a href="terms.html">Terms</a></nav><p>{DISC}</p>
<p>© 2026 Tidy Kitchen Finds. Product names belong to their owners; prices and availability change on Amazon.</p></div></footer></body></html>"""
def schema_for(slug,title,desc,faq):
    return {"@context":"https://schema.org","@graph":[
      {"@type":"Article","headline":title,"description":desc,"image":BASE+"og/"+slug+".svg","author":{"@type":"Organization","name":"Tidy Kitchen Finds"},"publisher":{"@type":"Organization","name":"Tidy Kitchen Finds"},"mainEntityOfPage":BASE+slug+".html"},
      {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":BASE},{"@type":"ListItem","position":2,"name":title,"item":BASE+slug+".html"}]},
      {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]}]}
FAVICON_SVG='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#b23a2e"/><text x="30" y="46" font-family="Georgia,serif" font-size="38" font-weight="700" fill="#ffffff" text-anchor="middle">T</text><path d="M42 12c6-2 10 0 12 0-1 6-4 10-10 11-3-3-3-7-2-11z" fill="#7a9a5b"/><path d="M43 22c2-4 5-7 9-9" stroke="#ffffff" stroke-width="1.6" fill="none" stroke-linecap="round"/></svg>'
open(os.path.join(OUT,"favicon.svg"),"w").write(FAVICON_SVG)
os.makedirs(os.path.join(OUT,"assets"),exist_ok=True)
open(os.path.join(OUT,"assets/style.css"),"w").write(CSS)

CARD_IMG={
"Two-tier under-sink organiser":"two-tier-under-sink","Two-tier sliding under-sink rack":"two-tier-under-sink",
"Clear airtight pantry containers":"clear-airtight-pantry-containers","Airtight clear container set":"clear-airtight-pantry-containers",
"Adjustable drawer dividers":"adjustable-drawer-dividers",
"Fridge bins with handles":"fridge-bins-handles","Clear fridge bins with handles":"fridge-bins-handles",
"Vegetable chopper":"vegetable-chopper","Multi-blade vegetable chopper":"vegetable-chopper",
"Lazy Susan turntables":"lazy-susan-turntable","Turntable for jars and sauces":"lazy-susan-turntable","Turntable for sauces and oils":"lazy-susan-turntable",
"Portable cleaning caddy":"cleaning-caddy","Cleaning supply caddy":"cleaning-caddy",
"Refillable spray bottles with labels":"refillable-spray-bottles","Microfibre cloth pack":"microfibre-cloths",
"Sink caddy for sponge and brush":"sink-caddy","Small countertop trash bin":"countertop-trash-bin",
"Refillable soap and lotion dispensers":"soap-dispensers","Countertop tray or riser station":"coffee-tray-station",
"Mug rack or under-cabinet hooks":"mug-rack-hooks","Syrup and bottle organiser":"syrup-bottle-organiser",
"Airtight coffee canister":"coffee-canister","Small knock box or grounds container":"knock-box",
"Drawer organiser for pods and filters":"pod-drawer-organiser","Produce saver containers":"produce-saver-containers",
"Stackable egg holder":"egg-holder","Freezer storage bins":"freezer-bins","Reusable freezer bags":"freezer-bags",
"Clear closet shelf dividers":"closet-shelf-dividers","Entryway drop-zone baskets":"entryway-baskets",
"Wall-mounted mop and broom holder":"mop-broom-holder","Divided laundry hamper":"laundry-hamper",
"Cable management box":"cable-box","Linen closet baskets with labels":"linen-baskets",
"Silicone stretch lids":"silicone-stretch-lids","Nesting measuring cups and spoons":"measuring-cups-spoons",
"Y-peeler with a comfortable grip":"y-peeler","Digital kitchen scale":"kitchen-scale",
"Jar opener with grip pads":"jar-opener","Stackable shelf risers":"stackable-shelf-risers",
"Shelf risers for cans and jars":"stackable-shelf-risers","Clear storage bins with handles":"clear-storage-bins",
"Stackable clear bins":"clear-storage-bins","Over-cabinet-door racks":"over-cabinet-door-racks",
"Countertop utensil crock with divider":"utensil-crock","Pantry labels":"pantry-labels",
"Can organizer rack":"can-organizer-rack","Basket bins for packets and snacks":"basket-bins-pantry",
"Over-the-door pantry rack":"over-door-pantry-rack","Magnetic knife strip":"magnetic-knife-strip",
"Magnetic spice jars for the fridge side":"magnetic-spice-jars","Folding dish rack":"folding-dish-rack",
"Nesting mixing bowls and measuring sets":"nesting-mixing-bowls","Rolling slim cart":"rolling-slim-cart",
"Pull-out basket drawer":"pull-out-basket-drawer","Cabinet-door towel bar":"cabinet-door-towel-bar",
"Leak mat or tray":"leak-mat"}
import base64 as _b64
def card_img(name):
    slug=CARD_IMG.get(name)
    if not slug: return ""
    p=os.path.join(OUT,"card-src",slug+".webp")
    if not os.path.exists(p): return ""
    uri="data:image/webp;base64,"+_b64.b64encode(open(p,"rb").read()).decode()
    return f'<img loading="lazy" decoding="async" src="{uri}" alt="{esc(name)} in an organized kitchen" width="640" height="480">'
# roundup pages
for slug,title,desc,emoji,intro,products,tips,faq in PAGES:
    make_og(slug,title,slug+"-hero")
    body=f'<div class="narrow"><p class="crumb"><a href="./">Home</a> &nbsp;/&nbsp; Guides</p><p class="kicker">The Edit</p><h1>{esc(title)}</h1><p class="lede">{esc(desc)}</p></div><figure class="hero"><img fetchpriority="high" decoding="async" src="{IMG.get(slug+"-hero","")}" alt="{esc(title)}" width="1200" height="675"></figure><div class="narrow">'
    body+=f'<p class="disclosure"><strong>Affiliate disclosure:</strong> {DISC} Links on this page may earn us a commission at no extra cost to you. See our <a href="affiliate-disclosure.html">full disclosure</a>.</p>'
    body+=f"<p>{esc(intro)}</p></div><h2>Shop the edit</h2><div class=\"shopgrid\">"
    for _i,(name,why,look) in enumerate(products,1):
        from urllib.parse import quote_plus as _qp
        _kw=name.lower().replace("organiser","organizer").replace("microfibre","microfiber")
        body+=f'<a class="card" href="https://www.amazon.com/s?k={_qp(_kw)}&amp;tag=tidykitchen07-20" rel="sponsored nofollow noopener" target="_blank" aria-label="Check price on Amazon: {esc(name)}">{card_img(name)}<span class="num">No. {_i}</span><h3>{esc(name)}</h3><p>{esc(why)}</p><p class="look"><strong>What to look for:</strong> {esc(look)}</p><span class="btn">Check price on Amazon</span></a>'
    body+='</div><div class="narrow"><h2>Tips that make it stick</h2><ul>'+"".join(f"<li>{esc(t)}</li>" for t in tips)+"</ul>"
    body+='<h2>Frequently asked questions</h2><div class="faq">'+"".join(f"<h3>{esc(q)}</h3><p>{esc(a)}</p>" for q,a in faq)+"</div></div>"
    others=[p for p in PAGES if p[0]!=slug][:4]
    body+='<h2>Keep organizing</h2><div class="keep">'+"".join(f'<a href="{s}.html">{esc(t)}</a>' for s,t,*_ in others)+"</div>"
    open(os.path.join(OUT,slug+".html"),"w").write(page(slug,title,desc,body,schema_for(slug,title,desc,faq)))
# homepage
CATS={"kitchen-organization-ideas":"Organize","pantry-organization-storage":"Pantry","small-kitchen-storage-solutions":"Small Kitchen","under-sink-organization":"Organize","kitchen-gadgets-worth-having":"Gadgets","fridge-freezer-organization":"Fridge","coffee-bar-ideas":"Coffee","home-organization-hacks":"Home","cleaning-reset-routines":"Routines","amazon-kitchen-finds":"Shop"}
cards="".join(f'<article class="gcard"><a href="{s}.html"><img loading="lazy" decoding="async" src="{IMG.get(s+"-card","")}" alt="{esc(t)}" width="640" height="480"><p class="cat">{CATS.get(s,"Guides")}</p><h3>{esc(t)}</h3><p>{esc(d)}</p></a></article>' for s,t,d,e,*_ in PAGES[1:])
_f=PAGES[0]
home=f"""<div class="narrow" style="text-align:center"><p class="kicker">Kitchen Organization &amp; Storage</p><h1>Smart kitchen organization for small spaces</h1><p class="lede">Pantry storage, drawer organisers and everyday gadgets that earn their space — measured, practical, calm.</p></div>
<figure class="hero"><img fetchpriority="high" decoding="async" src="{IMG.get('hero','')}" alt="Organized kitchen with clear pantry jars and warm wooden shelves" width="1400" height="788"><figcaption>Everyday items, one obvious home each.</figcaption></figure>
<div class="catstrip"><a href="kitchen-organization-ideas.html">Organize</a><a href="pantry-organization-storage.html">Pantry</a><a href="small-kitchen-storage-solutions.html">Small Kitchen</a><a href="kitchen-gadgets-worth-having.html">Gadgets</a><a href="fridge-freezer-organization.html">Fridge</a><a href="coffee-bar-ideas.html">Coffee</a><a href="amazon-kitchen-finds.html">Shop</a></div>
<p class="disclosure"><strong>Affiliate disclosure:</strong> {DISC}</p>
<section class="feature"><a href="{_f[0]}.html"><img loading="lazy" decoding="async" src="{IMG.get(_f[0]+'-card','')}" alt="{esc(_f[1])}" width="900" height="675"></a><div><p class="kicker">Start here</p><a href="{_f[0]}.html"><h2>{esc(_f[1])}</h2></a><p>{esc(_f[2])}</p><p><a href="{_f[0]}.html"><strong>Read the guide →</strong></a></p></div></section>
<h2>The latest guides</h2><div class="grid">{cards}</div>
<div class="narrow"><h2>How we pick what to recommend</h2><p>Tidy Kitchen Finds shares practical pantry storage, drawer organisers, under-sink solutions and everyday kitchen gadgets that earn their space. Every guide explains what to look for and how to measure first, so you buy once and buy right.</p><p>We recommend product types, not hype: items that solve a daily friction, wash easily, and fit real apartment kitchens. We do not list prices because Amazon prices change; tap through to a listing to see the current price and reviews. When you buy through our links, we may earn a commission at no extra cost to you.</p></div>"""
make_og("index","Kitchen Organization & Storage Ideas","hero")
home_schema={"@context":"https://schema.org","@graph":[{"@type":"WebSite","name":"Tidy Kitchen Finds","url":BASE},{"@type":"Organization","name":"Tidy Kitchen Finds","url":BASE,"email":"nizampj23@gmail.com","image":BASE+"og/index.svg"}]}
open(os.path.join(OUT,"index.html"),"w").write(page("","Tidy Kitchen Finds — Kitchen Organization & Storage Ideas","Kitchen organization ideas, pantry storage, small kitchen solutions and everyday gadgets that earn their space.",home,home_schema))
# info pages
INFO=[
("about","About Tidy Kitchen Finds","Who we are and how we choose kitchen organization ideas and product recommendations.",
 f"""<h1>About Tidy Kitchen Finds</h1><p class="disclosure">{DISC}</p><p>Tidy Kitchen Finds is a small independent site about kitchen organization and home storage, written for people cooking in real, often small, kitchens. We publish practical guides on pantry storage, drawer organisation, under-sink solutions, fridge organisation and everyday gadgets.</p><p>We recommend product types based on usefulness, sizing and owner feedback. We do not accept payment for placement, and we update guides when better options appear. When you buy through links on this site, we may earn a commission from Amazon at no extra cost to you.</p><p>Questions or corrections: <a href="contact.html">contact us</a>.</p>"""),
("contact","Contact Tidy Kitchen Finds","Contact Tidy Kitchen Finds by email.",
 """<h1>Contact</h1><p>Questions, corrections or suggestions for a guide? Email us at <a href="mailto:nizampj23@gmail.com">nizampj23@gmail.com</a>.</p><p>We read every message and reply when we can. For order, delivery or return questions about a purchase, please contact Amazon directly through your Amazon account — we do not sell or ship products ourselves.</p>"""),
("privacy-policy","Privacy Policy","Privacy policy for Tidy Kitchen Finds: what data we collect and how affiliate links work.",
 """<h1>Privacy Policy</h1><p>Last updated: December 16, 2026.</p><h2>What we collect</h2><p>Tidy Kitchen Finds is a static website. We do not require accounts and we do not collect names, addresses or payment details. Our hosting provider may keep standard server logs (IP address, browser type, pages visited) for security and reliability.</p><h2>Cookies and affiliate links</h2><p>When you click a link to Amazon on this site, Amazon may place cookies on your device to track that you arrived from our link, so that we can earn a commission on qualifying purchases. Amazon's own privacy policy governs data Amazon collects. You can block or delete cookies in your browser settings; the site will still work.</p><h2>Analytics</h2><p>We may use privacy-respecting, aggregate analytics to understand which guides are read. We do not sell personal data.</p><h2>Email</h2><p>If you email us, we use your address only to reply. We do not add you to mailing lists without your consent.</p><h2>Children</h2><p>This site is intended for adults and does not knowingly collect data from children.</p><h2>Changes</h2><p>We may update this policy; the date above will change when we do. Questions: <a href="mailto:nizampj23@gmail.com">nizampj23@gmail.com</a>.</p>"""),
("affiliate-disclosure","Affiliate Disclosure","How Tidy Kitchen Finds earns money through the Amazon Associates program.",
 f"""<h1>Affiliate Disclosure</h1><p class="disclosure">{DISC}</p><p>Tidy Kitchen Finds is a participant in the Amazon Services LLC Associates Program, an affiliate advertising program designed to provide a means for sites to earn advertising fees by advertising and linking to Amazon.com.</p><p>When you click a product link on this site and make a purchase on Amazon, we may earn a commission. This does not change the price you pay. Prices and availability shown on Amazon are accurate as of the date and time indicated on Amazon's site and are subject to change; any price displayed on Amazon at the time of purchase will apply.</p><p>We recommend product types we believe are genuinely useful for small kitchens. Affiliate income does not decide what we recommend, and we do not accept payment from brands for placement in our guides.</p>"""),
("terms","Terms of Use","Terms of use for Tidy Kitchen Finds.",
 """<h1>Terms of Use</h1><p>Last updated: December 16, 2026.</p><p>By using Tidy Kitchen Finds you agree to these terms. Content on this site is for general information about kitchen organization and home storage. It is not professional advice; always follow manufacturer instructions for any product, especially for installation, food storage temperatures and cleaning chemicals.</p><h2>Product information</h2><p>We describe product types and features in good faith, but specifications, prices and availability change. The listing on Amazon at the time of purchase governs your transaction, which is between you and Amazon or its sellers — not with us.</p><h2>Intellectual property</h2><p>Text and design on this site belong to Tidy Kitchen Finds unless stated otherwise. Product names and trademarks belong to their owners.</p><h2>Liability</h2><p>We work to keep information accurate but cannot guarantee it. To the extent permitted by law, we are not liable for losses arising from use of this site or products bought through it.</p><h2>Contact</h2><p><a href="mailto:nizampj23@gmail.com">nizampj23@gmail.com</a></p>"""),
]
for slug,title,desc,body in INFO:
    sch={"@context":"https://schema.org","@type":"WebPage","name":title,"description":desc,"url":BASE+slug+".html"}
    open(os.path.join(OUT,slug+".html"),"w").write(page(slug,title,desc,f'<div class="narrow">{body}</div>',sch,og_slug="index",og_alt="Organized kitchen with clear pantry jars and warm wooden shelves"))
# sitemap robots llms
urls=[BASE]+[BASE+p[0]+".html" for p in PAGES]+[BASE+i[0]+".html" for i in INFO]
sm='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"<url><loc>{u}</loc><lastmod>2026-12-18</lastmod></url>\n" for u in urls)+"</urlset>\n"
open(os.path.join(OUT,"sitemap.xml"),"w").write(sm)
open(os.path.join(OUT,"robots.txt"),"w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n")
llms="# Tidy Kitchen Finds\n\nKitchen organization and home storage guides for small spaces.\n\n## Guides\n"+"\n".join(f"- [{p[1]}]({BASE}{p[0]}.html): {p[2]}" for p in PAGES)+f"\n\n## About\n- [About]({BASE}about.html)\n- [Affiliate Disclosure]({BASE}affiliate-disclosure.html)\n\n{DISC}\n"
open(os.path.join(OUT,"llms.txt"),"w").write(llms)
open(os.path.join(OUT,"README.md"),"w").write("# Tidy Kitchen Finds\n\nStatic site for GitHub Pages repo `avigyani/tidy-kitchen-finds`, live at https://avigyani.com/tidy-kitchen-finds/\n\nAffiliate buttons link to Amazon search with tag tidykitchen07-20, rel=\"sponsored nofollow noopener\".\n")
print("built",len(urls),"urls")
