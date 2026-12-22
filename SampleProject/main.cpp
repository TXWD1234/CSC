#include <bits/stdc++.h>

using namespace std;

using u8 = uint8_t;
using u32 = uint32_t;
using u64 = uint64_t;
using i8 = int8_t;
using i32 = int32_t;
using i64 = int64_t;
using f32 = double;
using f64 = double;

i64 arr[200005]; // inclusive psa

int main(int argc, char* argv[]) {
	std::ios::sync_with_stdio(0);
	std::cin.tie(0);
	std::cout.tie(0);

	i64 n, q;
	cin >> n >> q;

	i64 acc = 0;
	for (i64 i = 0; i < n; i++) {
		i64 v;
		cin >> v;
		arr[i] = acc;
		acc += v;
	}
	arr[n] = acc;

	for (i64 i = 0; i < q; i++) {
		i64 l, r, h;
		cin >> l >> r >> h;
		l--;
		cout << ((arr[r] - arr[l] > h) ? "YES\n" : "NO\n");
	}
}