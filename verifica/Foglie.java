import java.util.*;
import java.util.stream.*;

/** Controllo (d): conteggio diretto di a(n), senza formula e senza usare il fatto da dimostrare.
 *
 *  Ogni albero con n+1 nodi (n >= 1) ha una foglia: tolta quella, resta un albero con n nodi. Quindi gli insiemi di
 *  coppie degli alberi con n+1 nodi sono tutti e soli quelli che si ottengono da un insieme per n nodi attaccando una
 *  foglia a un suo nodo, in uno dei due versi:
 *      foglia -> nodo: la coppia (a,b) del nodo diventa (a+1,b) e si aggiunge la foglia (0,1)
 *      nodo -> foglia: la coppia (a,b) del nodo diventa (a,b+1) e si aggiunge la foglia (1,0)
 *  Il risultato dipende solo dalla coppia (a,b), non dall'albero: basta tenere gli insiemi, senza gli alberi.
 *  Si parte da n = 2, dove c'e' un solo insieme, {(1,0),(0,1)}.
 *
 *  Un insieme e' scritto come (L, R, altre coppie in ordine): L foglie (0,1), R foglie (1,0). Gli insiemi con gli stessi
 *  L ed R stanno insieme in un blocco, e ogni blocco si calcola da solo. I doppioni si riconoscono da una somma di
 *  numeri casuali di 64 bit, uno per coppia: due insiemi diversi con la stessa somma farebbero solo contare di MENO.
 *
 *  Uso: java -Xmx1500m Foglie.java 26        stampa n, a(n), millisecondi */
public class Foglie {
    static final int MAX = 40;
    static final long[][] H = new long[MAX][MAX];

    /** Un blocco: gli insiemi uno dopo l'altro in un solo vettore. Ognuno e' k, a1, b1, ..., ak, bk (coppie in ordine). */
    static class Blocco {
        byte[] v = new byte[64];
        int fine = 0;
        long quanti = 0;

        void aggiungi(byte[] w, int k) {
            int serve = 1 + 2 * k;
            if (fine + serve > v.length) v = Arrays.copyOf(v, Math.addExact(v.length, Math.max(v.length / 2, 64)));
            v[fine] = (byte) k;
            System.arraycopy(w, 0, v, fine + 1, 2 * k);
            fine += serve;
        }
    }

    /** Insieme di numeri di 64 bit, a indirizzamento aperto (lo zero e' trattato a parte). */
    static class Visti {
        long[] t = new long[1024];
        int n = 0;
        boolean zero = false;

        boolean nuovo(long h) {
            if (h == 0) { boolean r = !zero; zero = true; return r; }
            if (2 * n >= t.length) {
                long[] vecchi = t;
                t = new long[2 * vecchi.length];
                for (long x : vecchi) if (x != 0) t[posto(x)] = x;
            }
            int p = posto(h);
            if (t[p] == h) return false;
            t[p] = h;
            n++;
            return true;
        }

        int posto(long h) {
            int m = t.length - 1, p = (int) (h ^ (h >>> 32)) & m;
            while (t[p] != 0 && t[p] != h) p = (p + 1) & m;
            return p;
        }
    }

    public static void main(String[] args) {
        int N = args.length > 0 ? Integer.parseInt(args[0]) : 24;
        SplittableRandom r = new SplittableRandom(7835);
        for (long[] q : H) for (int j = 0; j < MAX; j++) q[j] = r.nextLong();
        System.out.println("1 1 0");                                    // un nodo solo, coppia (0,0)
        Blocco[][] S = new Blocco[3][3];
        S[1][1] = new Blocco();
        S[1][1].aggiungi(new byte[0], 0);
        System.out.println("2 1 0");
        for (int n = 3; n <= N; n++) {
            long t = System.currentTimeMillis();
            final Blocco[][] prima = S;
            final int m = n;
            final boolean soloContare = n == N;
            Blocco[][] dopo = new Blocco[n + 1][n + 1];
            IntStream.range(0, (n + 1) * (n + 1)).parallel().forEach(i -> {
                int L = i / (m + 1), R = i % (m + 1);
                if (L + R <= m) dopo[L][R] = blocco(prima, L, R, soloContare);
            });
            long a = Arrays.stream(dopo).flatMap(Arrays::stream).filter(Objects::nonNull).mapToLong(b -> b.quanti).sum();
            System.out.println(n + " " + a + " " + (System.currentTimeMillis() - t));
            S = dopo;
        }
    }

    /** Tutti gli insiemi per n nodi con L foglie (0,1) ed R foglie (1,0), da quelli per n-1 nodi. */
    static Blocco blocco(Blocco[][] S, int L, int R, boolean soloContare) {
        Blocco out = new Blocco();
        Visti visti = new Visti();
        prova(S, L, R, 0, 1, 1, L, R, visti, out, soloContare);          // foglia -> foglia (0,1), che diventa (1,1)
        prova(S, L, R, 1, 1, 1, L, R, visti, out, soloContare);          // foglia (1,0) -> foglia, diventa (1,1)
        prova(S, L, R, 1, 2, 0, L - 1, R + 1, visti, out, soloContare);  // foglia -> foglia (1,0), che diventa (2,0)
        prova(S, L, R, 0, 0, 2, L + 1, R - 1, visti, out, soloContare);  // foglia (0,1) -> foglia, diventa (0,2)
        prova(S, L, R, -1, 1, 0, L - 1, R, visti, out, soloContare);     // foglia -> nodo che non e' una foglia
        prova(S, L, R, -1, 0, 1, L, R - 1, visti, out, soloContare);     // nodo che non e' una foglia -> foglia
        return out.quanti == 0 ? null : out;
    }

    /** Parte dagli insiemi con l foglie (0,1) ed r foglie (1,0). Se pa >= 0 la foglia che ha pa entrate, (0,1) o (1,0), diventa (a,b);
     *  se pa = -1 ogni coppia che non e' una foglia, a turno, aumenta di (a,b). */
    static void prova(Blocco[][] S, int L, int R, int pa, int a, int b, int l, int r,
                      Visti visti, Blocco out, boolean soloContare) {
        if (l < 0 || r < 0 || l >= S.length || r >= S.length || S[l][r] == null) return;
        if (pa == 0 && l == 0 || pa == 1 && r == 0) return;                 // la foglia da cambiare non c'e'
        byte[] v = S[l][r].v, w = new byte[2 * MAX];
        long foglie = L * H[0][1] + R * H[1][0];
        for (int p = 0, k; p < S[l][r].fine; p += 1 + 2 * k) {
            k = v[p];
            long h = foglie;
            for (int i = 0; i < k; i++) h += H[v[p + 1 + 2 * i]][v[p + 2 + 2 * i]];
            if (pa >= 0) {
                if (visti.nuovo(h + H[a][b])) registra(out, v, p, k, -1, a, b, w, soloContare);
            } else {
                for (int i = 0; i < k; i++) {
                    int x = v[p + 1 + 2 * i], y = v[p + 2 + 2 * i];
                    if (i > 0 && x == v[p - 1 + 2 * i] && y == v[p + 2 * i]) continue;      // coppia uguale alla precedente
                    if (visti.nuovo(h - H[x][y] + H[x + a][y + b])) registra(out, v, p, k, i, x + a, y + b, w, soloContare);
                }
            }
        }
    }

    /** Aggiunge a out l'insieme che sta in v da p, senza la coppia numero 'via' (se >= 0) e con (a,b) al posto giusto. */
    static void registra(Blocco out, byte[] v, int p, int k, int via, int a, int b, byte[] w, boolean soloContare) {
        out.quanti++;
        if (soloContare) return;
        int j = 0;
        boolean messa = false;
        for (int i = 0; i < k; i++) {
            if (i == via) continue;
            int x = v[p + 1 + 2 * i], y = v[p + 2 + 2 * i];
            if (!messa && (a < x || a == x && b < y)) { w[j++] = (byte) a; w[j++] = (byte) b; messa = true; }
            w[j++] = (byte) x;
            w[j++] = (byte) y;
        }
        if (!messa) { w[j++] = (byte) a; w[j++] = (byte) b; }
        out.aggiungi(w, j / 2);
    }
}
