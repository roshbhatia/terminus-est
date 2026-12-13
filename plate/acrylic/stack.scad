use <../v2/plate.scad>
// Dimensions in mm. XY coordinates below follow the KiCad top view (Y toward the typist).
// Select a flat part for DXF export, or assembly for the installed stack.
part = "assembly"; // [assembly, face, top, ring, base, coupon]
explode = 0;
$fn = 64;

plate_t = 1.6002; // .063 in clear
sheet_t = 2.9972; // .118 in
ring_count = 4;
// Straight outer rails and a pocket around the shoulders of the carrier PCB.
inner = [[-201,-65],[201,-65],[219.5,-40.3],[219.5,-16],[189.5,45.5],[99,65],
         [-99,65],[-189.5,45.5],[-219.5,-16],[-219.5,-40.3]];
mounts = [[-170,-74],[-48,-74],[48,-74],[170,-74],
          [-155,62.5],[-54,74],[54,74],[155,62.5]];
bootsel = [-3.487957,-47.967926]; // Pico footprint + (-3.5, -13.5)
reset = [28,-73];
module rounded_box(x,y,w,h,r) {
    translate([x+r,y+r]) offset(r=r) square([w-2*r,h-2*r]);
}
module holes(points, diameter) {
    for (p=points) translate(p) circle(d=diameter);
}

module key_square(k, width) {
    translate([k[0]*19.05-192.881257, k[1]*19.05-47.486226])
        square([width,width], center=true);
}
module key_well(right) {
    // One opening per hand. Each key has room for a full 19.05 mm cap envelope.
    hull() for (k=layout_positions())
        if ((k[0]>10)==right) key_square(k,21.5);
}

module profile(which) {
    mirror([0,1]) difference() {
        if (which=="coupon") square([62,26], center=true);
        else rounded_box(-227,-87,454,168,6);

        if (which=="coupon") {
            // Left to right on the drawing: 13.85, 14.00 and 14.15 mm.
            for (i=[-1:1]) translate([i*19.05,0])
                square([14+i*0.15,14+i*0.15], center=true);
        } else {
            holes(mounts,3.4);
            if (which=="ring") {
                polygon(inner);
                translate([-14,-90]) square([28,28]); // rear USB channel
                translate([18,-81.5]) square([20,19]); // reset body and wire path
            }
            if (which=="top") {
                for (k=layout_positions()) key_square(k,14);
                translate([-14,-90]) square([28,84]); // module clearance below the face
                holes([reset],3.2);
            }
            if (which=="face") {
                key_well(false);
                key_well(true);
                translate([-10,-90]) square([20,33]); // rear relief for the plug overmold
                holes([bootsel,reset],3.2);
            }
        }
    }
}

module layer(name, t, z, tint) {
    color(tint) translate([0,0,z]) linear_extrude(t) profile(name);
}
if (part=="assembly") {
    // Purchased SJ5312 feet, 13 mm from both edges. They are absent from the cut files.
    for (x=[-214,214], y=[-74,68])
        color([0.8,0.86,0.8,0.45]) translate([x,-y,-plate_t-5*sheet_t-3.5-5*explode])
            cylinder(d=12.7,h=3.5);
    layer("base",sheet_t,-plate_t-(ring_count+1)*sheet_t-5*explode,[0.88,0.94,0.95,0.35]);
    for(i=[1:ring_count])
        layer("ring",sheet_t,-plate_t-i*(sheet_t+explode),i==ring_count?[0.35,0.61,0.53,0.7]:[0.72,0.72,0.68]);
    layer("top",plate_t,-plate_t,[0.8,0.93,0.95,0.65]);
    layer("face",sheet_t,explode,[0.80,0.75,0.65]); // beige film on clear acrylic
} else {
    assert(part=="top" || part=="ring" || part=="base" || part=="face" || part=="coupon");
    profile(part);
}
