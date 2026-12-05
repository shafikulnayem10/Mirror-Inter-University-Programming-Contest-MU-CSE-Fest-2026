
#include <iostream>
using namespace std;

int edges[400005][2];

int main() {
    int t;
    cin >> t;

    while (t--) {
        int n, k;
        cin >> n >> k;

        int cnt = 0;

        if (n == 1 && k == 0) {
            cout << 0 << '\n';
        }

        else if (n == 4 && k == 3) {
            edges[cnt][0] = 1;
            edges[cnt++][1] = 2;

            edges[cnt][0] = 2;
            edges[cnt++][1] = 3;

            edges[cnt][0] = 3;
            edges[cnt++][1] = 4;
        }

        else if (k == 0 && n >= 5) {

            for (int i = 1; i < n; i++) {
                edges[cnt][0] = i;
                edges[cnt++][1] = i + 1;
            }

            edges[cnt][0] = n;
            edges[cnt++][1] = 1;
        }

        else if (k == 1 && n >= 6) {

            edges[cnt][0] = 1;
            edges[cnt++][1] = 2;

            for (int i = 4; i <= n; i++) {
                edges[cnt][0] = 2;
                edges[cnt++][1] = i;
            }

            for (int i = 3; i < n; i++) {
                edges[cnt][0] = i;
                edges[cnt++][1] = i + 1;
            }

            edges[cnt][0] = n;
            edges[cnt++][1] = 3;
        }

        else if (k == 2 && n >= 5) {

            edges[cnt][0] = 1;
            edges[cnt++][1] = 3;

            edges[cnt][0] = 2;
            edges[cnt++][1] = 4;

            edges[cnt][0] = 3;
            edges[cnt++][1] = 4;

            for (int i = 5; i <= n; i++) {
                edges[cnt][0] = 3;
                edges[cnt++][1] = i;

                edges[cnt][0] = 4;
                edges[cnt++][1] = i;
            }
        }

        else {
            cout << -1 << '\n';
            continue;
        }

        cout << cnt << '\n';

        for (int i = 0; i < cnt; i++) {
            cout << edges[i][0] << " "
                 << edges[i][1] << '\n';
        }
    }

    return 0;
}
