// Draws the home page map: azimuthal equidistant, centred on New York, so every route to New York is a straight line.
// Needs: d3-geo, topojson-client, world-atlas. Run: NODE_PATH=<node_modules> node build/map.cjs > build/map.svg
(async()=>{
const d3=require('d3-geo'); const topo=require('topojson-client'); const w=require('world-atlas/countries-110m.json');
const S=760, KM=11600, R=6371;
const p=d3.geoAzimuthalEquidistant().rotate([73.97,-40.75]).translate([S/2,S/2]).scale(S/2/(KM/R)).clipAngle(KM/R*180/Math.PI).precision(.5);
const path=d3.geoPath(p).digits(1), coarse=d3.geoPath(p).digits(0);
const F={'826':'uk','276':'germany','528':'netherlands','124':'canada','380':'italy','724':'spain','756':'switzerland','410':'south-korea','376':'israel','703':'slovakia'};
const C={uk:[-0.13,51.5],germany:[13.4,52.5],netherlands:[4.9,52.37],canada:[-79.38,43.65],italy:[9.19,45.46],spain:[-3.7,40.4],switzerland:[8.54,47.37],'south-korea':[126.98,37.57],israel:[34.78,32.08],slovakia:[17.1,48.15]};
const fs=topo.feature(w,w.objects.countries).features; let land='',focus='',us='';
for(const f of fs){const d=path(f); if(!d)continue; if(f.id==='840')us=d; else if(F[f.id])focus+=`<path data-c="${F[f.id]}" d="${d}"/>`; else land+=coarse(f);}
const n=p([-73.97,40.75]); let rings='';
for(const km of [3000,6000,9000]){const r=S/2*km/KM; rings+=`<circle cx="${S/2}" cy="${S/2}" r="${r.toFixed(1)}"/>`;}
let routes='',dots='';
for(const k in C){const q=p(C[k]).map(v=>v.toFixed(1)); routes+=`<line data-c="${k}" x1="${q[0]}" y1="${q[1]}" x2="${n[0]}" y2="${n[1]}"/>`; dots+=`<circle data-c="${k}" cx="${q[0]}" cy="${q[1]}" r="4"/>`;}
const lab=[3000,6000,9000].map(km=>`<text x="${S/2}" y="${(S/2+S/2*km/KM-6).toFixed(0)}">${km.toLocaleString('en-US')} km</text>`).join('');
process.stdout.write(`<svg class="map" viewBox="60 0 680 540" role="img" aria-label="Map centred on New York with a straight route from each of ten countries"><circle class="sea" cx="${S/2}" cy="${S/2}" r="${S/2}"/><path class="land" d="${land}"/><g class="focus">${focus}</g><path class="us" d="${us}"/><g class="rings">${rings}</g><g class="rl">${lab}</g><g class="routes">${routes}</g><g class="dots">${dots}</g><circle class="ny" cx="${n[0]}" cy="${n[1]}" r="8"/></svg>`);
for(const k in C) console.error(k,Math.round(d3.geoDistance(C[k],[-73.97,40.75])*R));
})();
