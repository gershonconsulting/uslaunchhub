// One set of rules for the website and the MCP server. a = answers, t = treaty text of the country ("E-1 and E-2", "E-2" or null).
function usRoutes(a, t) {
  var r = [], add = function (id, fit, why) { if (!r.some(function (x) { return x.id === id; })) r.push({ id: id, fit: fit, why: why }); };
  var S = 'Strong lead', P = 'Worth exploring';
  if (a.family === 'close') add('family', S, 'Close relatives of US citizens have no yearly limit and no queue for a number.');
  if (a.family === 'greencard') add('family', S, 'The queue for spouses and young children of green card holders is very short at the moment.');
  if (a.family === 'other') add('family', P, 'The route exists, but the queue can take from 6 to 14 years. Start it, and look at the other options too.');
  if (a.employer === 'offer') add('work', S, 'A US employer who sponsors you opens the H-1B, O-1 and other work visas.');
  if (a.employer === 'transfer') add('work', S, 'If you have worked a year for a company with a US office, an L-1 transfer avoids the lottery.');
  if (a.country === 'canada' && (a.degree === 'yes' || a.goal === 'work')) add('work', S, 'Canadians in listed professions can use the TN visa, which has no lottery.');
  if (a.recognized === 'yes') add('talent', S, 'Awards, publications, press or a leading role can support an O-1 visa or a green card you file yourself.');
  if (a.savings === 'high') add('invest', a.goal === 'retire' || a.goal === 'business' ? S : P, 'With $937,500 or more to invest, EB-5 can lead to a green card.');
  if (a.goal === 'business') {
    if (t) add('business', a.savings === 'low' ? P : S, a.savings === 'low' ? 'Your country has the E-2 treaty. The amount must be substantial for the business, so choose one that is cheap to start.' : 'Your country has the E-2 treaty, and you have savings to invest in a business you run.');
    else if (a.savings !== 'high') add('talent', P, 'Your country has no E-2 treaty. Founders with strong achievements sometimes qualify for an O-1.');
  }
  if (a.goal === 'study') add('study', S, 'Once a certified school accepts you, you can apply for an F-1 visa.');
  if (a.goal === 'retire') { add('retire', P, 'There is no retirement visa. This page explains what retired people really do.'); if (t && a.savings !== 'low') add('business', P, 'Some people run a small business with an E-2 visa.'); }
  if (a.goal === 'work' && a.employer === 'none') add('work', P, a.degree === 'yes' ? 'With a degree you can look for an employer who sponsors an H-1B.' : 'Without a degree, choices are fewer: seasonal work, or a company that transfers you.');
  if (a.goal !== 'study' && a.degree === 'yes' && a.recognized !== 'yes') add('talent', P, 'With an advanced degree and work that matters to the US, look at the national interest waiver.');
  if (a.goal !== 'study' && a.goal !== 'retire' && r.length < 3) add('study', P, 'A degree in the US can lead to one to three years of work in your field.');
  if (r.length < 4 && a.country !== 'canada' && a.country !== 'south-korea') add('lottery', P, 'If your country of birth is eligible, the entry costs $1. Registration may open in January 2027.');
  return r.sort(function (x, y) { return (x.fit === S ? 0 : 1) - (y.fit === S ? 0 : 1); }).slice(0, 5);
}
export { usRoutes };
