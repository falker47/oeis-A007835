import java.io.*;
import java.util.*;

/** Conteggio diretto per A007835, senza formula.
 *  Legge alberi non orientati (vettore dei padri, uno per riga), prova tutte le 2^(n-1) orientazioni degli archi
 *  e conta i multinsiemi distinti di coppie (entrata, uscita).
 *  Ogni multinsieme e' ridotto a una somma di 64 bit: una collisione potrebbe solo far contare di MENO. */
public class ContaOrientazioni {
    static final long[][] H = new long[32][32];

    public static void main(String[] a) throws IOException {
        SplittableRandom r = new SplittableRandom(20261223);
        for (long[] q : H) for (int j = 0; j < 32; j++) q[j] = r.nextLong();
        BufferedReader in = new BufferedReader(new InputStreamReader(System.in));
        Map<Integer, List<int[]>> perN = new TreeMap<>();
        for (String s; (s = in.readLine()) != null; ) {
            if (s.isBlank()) continue;
            int[] p = Arrays.stream(s.trim().split(" ")).mapToInt(Integer::parseInt).toArray();
            perN.computeIfAbsent(p.length, k -> new ArrayList<>()).add(p);
        }
        for (var e : perN.entrySet()) {
            long t = System.currentTimeMillis();
            int n = e.getKey();
            Set<Long> tutti = e.getValue().parallelStream().map(p -> orienta(p, n))
                               .collect(HashSet::new, Set::addAll, Set::addAll);
            System.out.println(n + " " + e.getValue().size() + " " + tutti.size() + " " + (System.currentTimeMillis() - t));
        }
    }

    static Set<Long> orienta(int[] p, int n) {
        int[] in = new int[n], out = new int[n];
        boolean[] su = new boolean[n];                    // su[i]: arco i -> padre
        for (int i = 1; i < n; i++) { in[i]++; out[p[i]]++; }
        long h = 0;
        for (int i = 0; i < n; i++) h += H[in[i]][out[i]];
        HashSet<Long> visti = new HashSet<>();
        visti.add(h);
        long prima = h;
        for (long c = 1; c < (1L << (n - 1)); c++) {      // codice di Gray: gira un arco alla volta
            int i = Long.numberOfTrailingZeros(c) + 1, q = p[i];
            h -= H[in[i]][out[i]] + H[in[q]][out[q]];
            if (su[i]) { out[i]--; in[i]++; in[q]--; out[q]++; } else { in[i]--; out[i]++; out[q]--; in[q]++; }
            su[i] = !su[i];
            h += H[in[i]][out[i]] + H[in[q]][out[q]];
            if (h != prima) { visti.add(h); prima = h; }
        }
        return visti;
    }
}
