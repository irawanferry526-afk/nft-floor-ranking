# Kandidat referensi — 23 entri (terverifikasi DOI)

Semua DOI di bawah sudah diuji: `doi.org` mengembalikan 302 ke penerbit. Metadata diambil dari OpenAlex,
bukan dari ingatan. **Tetap buka dan baca tiap paper sebelum disitasi** — metadata benar tidak berarti
klaim yang Anda ambil benar.

## ⚠ Tiga paper yang paling dekat dan wajib diposisikan

Ini bukan referensi latar belakang biasa. Ini pesaing klaim novelty Anda.

- **[1] Costa et al. (WWW 2023)** — representasi multimodal (gambar + teks + transaksi) untuk prediksi harga jual NFT. Paling dekat.
- **[3] Pala & Sefer (2024)** — prediksi harga & karakteristik penjualan lewat transfer learning atribut visual.
- **[4] Seyhan & Sefer (ICAIF 2023)** — prediksi harga via deep learning pada fitur visual.

Konsekuensinya: Anda **tidak bisa** mengklaim "pertama memakai fitur visual untuk prediksi NFT". Yang bisa diklaim: peringkat **lintas koleksi** (bukan harga token individual), target **floor price** (bukan harga jual), dan protokol lag + embargo yang menguji kebocoran. Nyatakan itu eksplisit di Pendahuluan, dan sitasi ketiganya di paragraf gap — kalau tidak, reviewer yang mengenal [1] akan menganggap Anda tidak membaca.

## Kluster A — Prediksi harga NFT (Pendahuluan & Tinjauan)

[1] Davide Costa, Lucio La Cava, Andrea Tagarelli, "Show me your NFT and I tell you how it will perform: Multimodal representation learning for NFT selling price prediction," *International World Wide Web Conference (WWW)*, 2023. doi: 10.1145/3543507.3583520.
[2] Indranil Ghosh, Esteban Alfaro, Matías Gámez, Noelia García, "Prediction and interpretation of daily NFT and DeFi prices dynamics: Inspection through ensemble machine learning & XAI," *International Review of Financial Analysis*, 2023. doi: 10.1016/j.irfa.2023.102558.
[3] Mustafa Pala, Emre Sefer, "NFT price and sales characteristics prediction by transfer learning of visual attributes," *The Journal of Finance and Data Science*, 2024. doi: 10.1016/j.jfds.2024.100148.
[4] Betul Seyhan, Emre Sefer, "NFT Primary Sale Price and Secondary Sale Prediction via Deep Learning," *ACM International Conference on AI in Finance (ICAIF)*, 2023. doi: 10.1145/3604237.3626896.
[5] Rasha Almajed, Abedallah Zaid Abualkishik, Amer M. Ibrahim, Nahia Mourad, "Forecasting NFT Prices on Web3 Blockchain Using Machine Learning to Provide SAAS NFT Collectors," *Fusion Practice and Applications*, 2022. doi: 10.54216/fpa.100205.
[6] Irene Henriques, Perry Sadorsky, "Forecasting NFT coin prices using machine learning: Insights into feature significance and portfolio strategies," *Global Finance Journal*, 2023. doi: 10.1016/j.gfj.2023.100904.
[7] Sudip Giri, Dongping Du, Mario G. Beruvides, "A systematic approach to predicting NFT prices using time series forecasting and macroeconomic factors in digital assets," *Cogent Economics & Finance*, 2025. doi: 10.1080/23322039.2025.2468387.
[8] Fang Lin, Yitong Yang, Jianjun He, "Cross-Modal Temporal Graph Transformers for Explainable NFT Valuation and Information-Centric Risk Forecasting in Web3 Markets," *Information*, 2026. doi: 10.3390/info17020112.
[9] Jiemin Zhang, Shulin Liu, Mengzhong Ma, "Forecasting Non-Fungible Token (NFT) Market Volatility Through Hybrid GARCH–LSTM Models," *Mathematics*, 2026. doi: 10.3390/math14214024.
[10] Shrey Jain, Camille Bruckmann, Chase McDougall, "NFT Appraisal Prediction: Utilizing Search Trends, Public Market Data, Linear Regression and Recurrent Neural Networks," *arXiv preprint*, 2022. doi: 10.48550/arxiv.2204.12932.

## Kluster B — Determinan harga & sinyal visual (pembenaran modalitas gambar)

[11] Amin Mekacher et al., "Heterogeneous rarity patterns drive price dynamics in NFT collections," *Scientific Reports*, 2022. doi: 10.1038/s41598-022-17922-5.
[12] Roman Kräussl, Alessandro Tugnetti, "Non-Fungible Tokens (NFTs): A Review of Pricing Determinants, Applications and Opportunities," *Journal of Economic Surveys*, 2022. doi: 10.1111/joes.12597.
[13] Chong Guan, Ding Ding, Jing Ren, Jiancang Guo, "Unveiling the aesthetic 'wow factor': The role of aesthetic incongruity and image quality in NFT art valuation with computer vision," *Electronic Markets*, 2024. doi: 10.1007/s12525-024-00722-2.
[14] Huiguo He et al., "Learning Profitable NFT Image Diffusions via Multiple Visual-Policy Guided Reinforcement Learning," *ACM MM*, 2023. doi: 10.1145/3581783.3612595.

[11] dan [13] adalah tulang punggung argumen "visual memang relevan secara ekonomi". Tanpa keduanya, memilih modalitas gambar terlihat seperti selera.

## Kluster C — Wash trading & kualitas data (Metode: pembersihan floor)

[15] Shijian Chen et al., "The Dark Side of NFTs: A Large-Scale Empirical Study of Wash Trading," *Asia-Pacific Symposium on Internetware*, 2024. doi: 10.1145/3671016.3674808.
[16] Massimo La Morgia et al., "A Game of NFTs: Characterizing NFT Wash Trading in the Ethereum Blockchain," *IEEE ICDCS*, 2023. doi: 10.1109/icdcs57875.2023.00018.
[17] Lin William Cong et al., "Crypto Wash Trading," *Management Science*, 2022. doi: 10.1287/mnsc.2021.02709.

Dipakai di sub-bab pembersihan: aturan self-trade dan listing anomali Anda punya dasar empiris, bukan karangan.

## Kluster D — Konteks pasar (Pendahuluan: mengapa horizon 7 hari masuk akal)

[18] Yizhi Wang et al., "Bubbles all the way down? Detecting and date-stamping bubble behaviours in NFT and DeFi markets," *Journal of Chinese Economic and Business Studies*, 2022. doi: 10.1080/14765284.2022.2138161.
[19] Dominic Michael Chalmers et al., "Beyond the bubble: Will NFTs and digital proof of ownership empower creative industry entrepreneurs?," *Journal of Business Venturing Insights*, 2022. doi: 10.1016/j.jbvi.2022.e00309.

## Kluster E — Metode (Metode: arsitektur & justifikasi baseline)

[20] Kaiming He et al., "Deep Residual Learning for Image Recognition," *IEEE CVPR*, 2016. doi: 10.1109/cvpr.2016.90.
[21] Liudmila Prokhorenkova et al., "CatBoost: unbiased boosting with categorical features," *NeurIPS*, 2018. doi: 10.48550/arxiv.1706.09516.
[22] Ravid Shwartz-Ziv, Amitai Armon, "Tabular data: Deep learning is not all you need," *Information Fusion*, 2021. doi: 10.1016/j.inffus.2021.11.011.
[23] Saeed Mohammadi Dashtaki et al., "HSIF: A Transformer-Based Cross-Attention Framework for Cryptocurrency Trend Forecasting via Multimodal Sentiment–Market Fusion," *IEEE Access*, 2025. doi: 10.1109/access.2025.3605522.

[22] wajib untuk membenarkan CatBoost sebagai baseline tabular kuat, bukan pilihan malas. [23] contoh fusion pada aset kripto — bandingkan, jangan tiru buta.

## Catatan pemakaian

- 23 entri belum mencapai 20 referensi minimum JTSI hanya jika semuanya dipakai; target akhir 25–30.
- Rasio terbitan 10 tahun terakhir sudah >80% (mayoritas 2022–2026), memenuhi syarat JTSI.
- Masih kurang: satu-dua paper tentang peringkat/ranking lintas aset dan satu tentang ResNet-50 sebagai ekstraktor fitur beku.
- Setelah dibaca, entri yang tidak benar-benar mendukung klaim dibuang — daftar panjang tanpa fungsi melemahkan tinjauan.
