// Independent one-block-at-a-time enumeration. Input: already certified
// bases.txt.
#include <algorithm>
#include <bitset>
#include <cassert>
#include <iostream>
#include <vector>
using namespace std;
const int N = 12, H = 1 << (N - 1);
int cost[2 * H], d[N], q[N], A, id;
vector<int> rows;
long long steps, solutions;
bool good(int a, int b) {
  int c = a & b;
  return !c || __builtin_parity(c);
}
void add(int x, int t) {
  for (int y = x; y; y &= y - 1) {
    int i = __builtin_ctz(y);
    d[i] += t;
    q[i] += t * cost[x];
  }
}
void solve(const vector<int> &pool, int last = -1, int at = -1) {
  ++steps;
  int num[N] = {};
  vector<int> live;
  for (int x : pool) {
    if (at != -1 && (x & (1 << at)) && x <= last)
      continue;
    int y = x;
    for (; y; y &= y - 1) {
      int i = __builtin_ctz(y);
      if (d[i] >= N - 1 || q[i] + cost[x] > A)
        break;
    }
    if (y)
      continue;
    live.push_back(x);
    for (y = x; y; y &= y - 1)
      num[__builtin_ctz(y)]++;
  }
  int j = -1;
  for (int i = 0; i < N; i++)
    if (d[i] < N - 1) {
      if (num[i] + d[i] < N - 1)
        return;
      if (j < 0 || num[i] + d[i] < num[j] + d[j])
        j = i;
    }
  if (j < 0) {
    solutions++;
    for (int i = 0; i < N; i++)
      assert(d[i] == N - 1 && q[i] <= A);
    cout << id;
    for (int x : rows)
      cout << " " << x;
    cout << "\n";
    return;
  }
  if (at != -1 && d[at] < N - 1)
    j = at;
  for (int x : live)
    if (x & (1 << j)) {
      vector<int> next;
      for (int y : live)
        if (good(x, y))
          next.push_back(y);
      rows.push_back(x);
      add(x, 1);
      solve(next, x, j);
      add(x, -1);
      rows.pop_back();
    }
}
int main() {
  for (int i = 1; i < 2 * H; i++)
    cost[i] = __builtin_popcount(i) - 2;
  for (id = 0;; id++) {
    rows.clear();
    steps = solutions = A = 0;
    for (int j = 1; j < N; j++) {
      int x;
      if (!(cin >> x))
        return j == 1 && id == 314 ? 0 : 1;
      if (x <= 0 || x >= H)
        return 1;
      rows.push_back(x | H);
      A += cost[x | H];
    }
    for (int x : rows)
      add(x, 1);
    vector<int> pool;
    for (int x = 1; x < H; x++)
      if (!__builtin_parity(x) &&
          all_of(rows.begin(), rows.end(), [&](int y) { return good(x, y); }))
        pool.push_back(x);
    solve(pool);
    for (int x : rows)
      add(x, -1);
  }
}
