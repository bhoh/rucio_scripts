# 1. 새 환경 생성 (gfal2와 rucio-clients 포함)
micromamba create -n cms-grid python=3.10 -c conda-forge
micromamba activate cms-grid

# 2. 필수 패키지 설치
micromamba install -c conda-forge rucio-clients python-gfal2 gfal2-util xrootd voms -y
