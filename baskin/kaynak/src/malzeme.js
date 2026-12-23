// Malzemeler: s = bir döşemenin metre karşılığı, c = ortalama renk (sRGB 0-255), ses = adım/isabet sesi, del = mermi geçirgenliği (0-1)
export const MAL = {
  tas:      { s: 3.0, c: [200, 178, 142], ses: 'tas', del: 0.25 },   // kesme taş duvar
  siva:     { s: 4.0, c: [212, 194, 164], ses: 'tas', del: 0.25 },   // sıva
  parke:    { s: 3.0, c: [158, 142, 120], ses: 'tas', del: 0.2 },    // taş yer döşemesi
  toprak:   { s: 5.0, c: [176, 146, 104], ses: 'kum', del: 0.2 },
  ahsap:    { s: 2.0, c: [134, 98, 62],   ses: 'ahsap', del: 0.8 },
  sandik:   { s: 1.0, c: [156, 116, 70],  ses: 'ahsap', del: 0.8 },  // yüzeye oturan sandık
  beton:    { s: 4.0, c: [150, 148, 142], ses: 'tas', del: 0.25 },
  asfalt:   { s: 5.0, c: [84, 86, 88],    ses: 'tas', del: 0.2 },
  oluklu:   { s: 2.4, c: [176, 176, 176], ses: 'metal', del: 0.5 },  // konteyner sacı (renklendirilir)
  sac:      { s: 2.0, c: [150, 154, 156], ses: 'metal', del: 0.6 },
  metal:    { s: 2.0, c: [128, 130, 132], ses: 'metal', del: 0.45 },
  fayans:   { s: 1.6, c: [214, 214, 206], ses: 'tas', del: 0.25 },
  karo:     { s: 2.4, c: [148, 146, 142], ses: 'tas', del: 0.2 },
  balast:   { s: 2.5, c: [96, 92, 88],    ses: 'kum', del: 0.2 },
  tugla:    { s: 2.0, c: [150, 92, 72],   ses: 'tas', del: 0.25 },
  duz:      { s: 3.0, c: [200, 200, 200], ses: 'tas', del: 0.5 },    // boyalı düz yüzey (renklendirilir)
  kumas:    { s: 1.5, c: [200, 200, 200], ses: 'kum', del: 1 },
  cam:      { s: 2.0, c: [52, 62, 70],    ses: 'cam', del: 1 },
  isik:     { s: 1.0, c: [255, 255, 255], ses: 'cam', del: 1 },
};
export const MALADI = Object.keys(MAL);
