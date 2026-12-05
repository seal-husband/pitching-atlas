# explore：記事に至るまでの探索

記事（`src/01`〜`16`）にたどり着くまでの探索の記録。もとは別リポジトリ `pitch-vectors` にあったものを、
記事と重ならない部分だけここに移した。番号は `pitch-vectors` のときのまま（欠番は記事側にある）。

探索のスクリプトは記事のスクリプトの出力（`output/plane_2026.npz`、`output/peaks_2026.parquet` など）を
読むので、先に記事の方を動かす。

```
python run_all.py            # 記事（src/）
python run_all.py explore    # 探索（explore/src/）。python run_all.py explore 16 17 のように一部だけも可
python run_all.py all        # 両方
```

中間結果は `explore/output/`、図は `explore/output/figures/`、ページとそのデータは `explore/web/` に出る
（ページは記事と同じく `explore/web` で `python -m http.server 8000` を立てて開く）。

## スクリプト

```
01_vector_space.py       一球を速球からのベクトルにし、球種の箱を検分する
02_origin_and_metric.py  原点の候補と inch↔mph の物理換算（0.63 in/mph）
03_sphere.py             原点Eで球面に載せ、立体角一定の窓で密度と谷を数える（ほかの多くがモジュールとして使う）
04_viz_data.py           可視化用データ → web/sphere_data.js
web/sphere.html          回せる雲・全球の正積方位図・谷の断面・長さの比較
05_plane.py              原点Eを通る平面（大円）は当てはまらないことの確認
06_flat_arsenal.py       自由な平面なら持ち球は薄い板。偽の持ち球との比較
07_what_the_plane_is.py  滞空時間の見かけではない（加速度でも残る）
09_what_savant_loses.py  変化量図が失う球速は投手内の20%（平面からのずれ）＋投手の高さ
10_pitcher_cards_data.py 投手別データ → web/pitchers_data.js
web/pitchers.html        正面図（横×縦）と側面図（球速×縦）を並べた投手別ビューア（Savant色）
11_vs_savant.py          Savant の「同ラベル平均との球速差」との比較
12_spin_rate_route.py    PP は回転数経由ではない（向きで決まる）
14_resolution.py         軸ごとのピーク分離度 Rs
15_spectra_figure.py     投手の持ち球スペクトル（各軸への射影）→ output/figures/15_spectra.png
16_mcr.py, 17_mcr_components.py  多変量スペクトル分解（NMF）：ピークシフトで球種が割れる → output/figures/17_mcr_*.png
20_glove_fan.py          グラブ側の扇（向きθ・距離ρ）と、ピーク集合の EMD による投手の近さ
21_ff_reference.py       全員フォーシーム基準へ（投げない投手は SI/FC から換算）
22_two_fans.py           グラブ側（θ・ρ）と腕側（θ・Δv）の二つの扇、片側・全体の EMD → web/fans_data.js
web/glove.html           持ち球の二つの扇と投手の地図
23_four_numbers.py       4つの数（腕側・グラブ側 × 横・縦、使用率×変化量）の検証
24_four_map_data.py      4つの数の地図データ → web/four_data.js
web/four.html            腕側とグラブ側の2枚並びの地図（同じインチ尺度）
25_projection.py         4つの数を減らす候補（比・差・量・主成分）の比較
```

`run_all.py explore` は、記事の `src/06_valleys.py` を純度 0.9 でも動かす
（`output/figures/06_valleys_pure.png`：90%以上が一つの球種のピークだけで見た谷）。

## pitch-vectors の番号との対応

スクリプトの説明文には `pitch-vectors` のときの番号が残っている。記事側に移った番号は次のとおり。

| pitch-vectors | pitching-atlas |
|---|---|
| 00_fetch_statcast | src/00_fetch_statcast |
| 08_the_plane | src/01_pitch_plane |
| 13_pp_vs_outcomes | src/03_stuff_standin |
| 16_mcr の一球の表 | src/04_pitch_table |
| 18_peak_table | src/05_peaks |
| 19_peak_alignment | src/06_valleys |
| 21_ff_reference＋23_four_numbers | src/07_four_numbers（探索側にも 21・23 を残す） |
| 26_three_axes_data | src/08_map |
| 27_separation_check | src/09_separation |
| 28_logratio | src/10_reliability |
| 29_map_vs_stuff | src/11_map_vs_stuff |
| 30_threats | src/12_stability |
| 31_projection_vs_raw | src/13_projection_vs_raw |
| 32_note_figures | src/15_note_figures |
| 33_offplane_check | src/14_offplane_check |
| web/three.html | web/three.html |
