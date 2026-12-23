/* Le frein à disque (5e C1.2) : voir freins.js, commun aux trois freins. */
import { frein } from '/freins.js';
export const construire = (K) => frein(K, 'disque');
