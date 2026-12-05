# explore — 探索の記録

本線（`src/`）にたどり着くまでの探索。もとは別リポジトリ `pitch-vectors` だったものを、
本線と重複しない部分だけ移した。番号は pitch-vectors のときのまま（途中が抜けている番号は、
本線に移ったスクリプト。下の対応表を参照）。

## 動かし方

本線の結果（`output/plane_YYYY.npz`、`output/peaks_2026.parquet` など）を使うので、本線を先に実行する。

```
python run_all.py                  # 本線（リポジトリの一番上で）
python explore/run_all.py          # 探索のスクリプト全部。python explore/run_all.py 16 17 のように一部だけも可
```

データは本線と同じ `data/statcast_YYYY.parquet`（環境変数 `PITCHING_ATLAS_DATA` も同じ）。
置き場所は `explore/src/paths.py` が決める。

| 種類 | 置き場所 |
|---|---|
| 中間結果・ログ | `output/explore/`（含めない） |
| 図 | `output/figures/explore/`（含める） |
| ページとそのデータ | `explore/web/*.html`、`explore/web/*_data.js`（データは含めない） |

ページは、データを書き出したあとで `explore/web/` に簡易サーバーを立てて開く。

```
cd explore/web
python -m http.server 8000         # http://localhost:8000/sphere.html など
```

| ページ | 内容 | データを書くスクリプト |
|---|---|---|
| sphere.html | 球面への投影と谷の断面（初期の探索） | 04 |
| pitchers.html | 投手ごとの持ち球の正面図（横×縦）と側面図（球速×縦） | 10 |
| glove.html | 腕側・グラブ側の二つの扇 | 22 |
| four.html | 腕側とグラブ側の4つの数を2枚並べた地図 | 24 |

投手の地図（three.html）は本線の `web/` にある。

## スクリプト

```
src/paths.py             置き場所（本線の src/paths.py をそのまま使い、探索用の出力先を足す）
src/01_vector_space.py   一球を速球からのベクトルにし、球種の箱を検分する
src/02_origin_and_metric.py  原点の候補と inch↔mph の物理換算（0.63 in/mph）
src/03_sphere.py         原点Eで球面に載せ、立体角一定の窓で密度と谷を数える（ほかの探索スクリプトが読み込む共通部分も含む）
src/04_viz_data.py       可視化用データ → web/sphere_data.js
src/05_plane.py          原点Eを通る平面（大円）は当てはまらないことの確認
src/06_flat_arsenal.py   自由な平面なら持ち球は薄い板。偽の持ち球との比較
src/07_what_the_plane_is.py  滞空時間の見かけではない（加速度でも残る）
src/09_what_savant_loses.py  変化量図が失う球速は投手内の20%（平面からのずれ）＋投手の高さ
src/10_pitcher_cards_data.py 投手別データ → web/pitchers_data.js
src/11_vs_savant.py      Savant の「同ラベル平均との球速差」との比較
src/12_spin_rate_route.py  PP は回転数経由ではない（向きで決まる）
src/14_resolution.py     軸ごとのピーク分離度 Rs
src/15_spectra_figure.py 投手の持ち球スペクトル（各軸への射影）
src/16_mcr.py, 17_mcr_components.py  多変量スペクトル分解（NMF）：ピークシフトで球種が割れる
src/20_glove_fan.py      グラブ側の扇（向きθ・距離ρ）と、ピーク集合の EMD による投手の近さ
src/21_ff_reference.py   全員フォーシーム基準へ（投げない投手は SI/FC から換算）
src/22_two_fans.py       グラブ側（θ・ρ）と腕側（θ・Δv）の二つの扇、片側・全体の EMD → web/fans_data.js
src/23_four_numbers.py   4つの数（腕側・グラブ側 × 横・縦、使用率×変化量）の検証
src/24_four_map_data.py  4つの数の地図データ（計算は本線 07）→ web/four_data.js
src/25_projection.py     4つの数を減らす候補（比・差・量・主成分）の比較
```

## 本線に移ったスクリプト（pitch-vectors の番号 → 本線の番号）

```
08_the_plane          → src/01_pitch_plane.py
13_pp_vs_outcomes     → src/03_stuff_standin.py
16_mcr（一球の表の部分）→ src/04_pitch_table.py
18_peak_table         → src/05_peaks.py
19_peak_alignment     → src/06_valleys.py
24_four_map_data（4つの数の計算）→ src/07_four_numbers.py
26_three_axes_data    → src/08_map.py
27_separation_check   → src/09_separation.py
28_logratio           → src/10_reliability.py
29_map_vs_stuff       → src/11_map_vs_stuff.py
30_threats            → src/12_stability.py
31_projection_vs_raw  → src/13_projection_vs_raw.py
32_note_figures       → src/15_note_figures.py
33_offplane_check     → src/14_offplane_check.py
```

本線の 02（投手ごとの高さ C）と 16（全投球の雲）は、本線にしかない。
