use <../v2/plate.scad>
// Dimensions in mm. XY coordinates below follow the KiCad top view (Y toward the typist).
// Select a flat part for DXF export, or assembly for the installed stack.
part = "assembly"; // [assembly, top, ring, base, guard, coupon]
explode = 0;
$fn = 64;

plate_t = 1.6002; // .063 in clear
sheet_t = 2.9972; // .118 in
ring_count = 4;
guard_gap = 10;   // rigid spacers above the plate
outer = [[-207,-87],[207,-87],[236,-45],[236,-13],[202,58],[107,82],
         [-107,82],[-202,58],[-236,-13],[-236,-45]];
inner = [[-201,-67],[201,-67],[222,-41],[222,-17],[190,46],[100,67],
         [-100,67],[-190,46],[-222,-17],[-222,-41]];
mounts = [[-170,-74],[-48,-74],[48,-74],[170,-74],
          [-155,62.5],[-54,74],[54,74],[155,62.5]];
guard_mounts = [mounts[1],mounts[2]];
bootsel = [-3.487957,-47.967926]; // Pico footprint + (-3.5, -13.5)
reset = [28,-73];
guard = [[-56,-83],[56,-83],[56,-66],[39,-60],[15,-39],[-14,-39],[-20,-55],[-56,-65]];
module holes(points, diameter) {
    for (p=points) translate(p) circle(d=diameter);
}

module profile(which) {
    mirror([0,1]) difference() {
        if (which=="guard") polygon(guard);
        else if (which=="coupon") square([62,26], center=true);
        else polygon(outer);

        if (which=="coupon") {
            // Left to right on the drawing: 13.85, 14.00 and 14.15 mm.
            for (i=[-1:1]) translate([i*19.05,0])
                square([14+i*0.15,14+i*0.15], center=true);
        } else if (which=="guard") {
            holes(guard_mounts,3.4);
            holes([bootsel,reset],3.2);
        } else {
            holes(mounts,3.4);
            if (which=="ring") {
                polygon(inner);
                translate([-14,-90]) square([28,28]); // rear USB channel
                translate([18,-81.5]) square([20,19]); // reset body and wire path
            }
            if (which=="top") {
                for (k=layout_positions())
                    translate([k[0]*19.05-192.881257, k[1]*19.05-47.486226])
                        square([14,14], center=true);
                translate([-14,-90]) square([28,84]); // Pico and plug clearance
                translate(reset) square([14,14],center=true);
            }
        }
    }
}

module layer(name, t, z, tint) {
    color(tint) translate([0,0,z]) linear_extrude(t) profile(name);
}
if (part=="assembly") {
    layer("base",sheet_t,-plate_t-(ring_count+1)*sheet_t-5*explode,"DimGray");
    for(i=[1:ring_count])
        layer("ring",sheet_t,-plate_t-i*(sheet_t+explode),[0.35,0.61,0.53,0.7]);
    layer("top",plate_t,-plate_t,[0.8,0.93,0.95,0.65]);
    layer("guard",sheet_t,guard_gap+explode,[0.8,0.93,0.95,0.65]);
} else {
    assert(part=="top" || part=="ring" || part=="base" || part=="guard" || part=="coupon");
    profile(part);
}
