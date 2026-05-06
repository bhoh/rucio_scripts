import os
import sys
from rucio.client.didclient import DIDClient
from rucio.client.downloadclient import DownloadClient

def main():
    # 1. 설정 변수
    dataset_scope = 'cms'
    #dataset_name = '/TTW-WtoQQ-1Jets_TuneCP5_13p6TeV_amcatnloFXFXold-pythia8/RunIII2024Summer24NanoAODv15-150X_mcRun3_2024_realistic_v2-v2/NANOAODSIM'
    dataset_name = '/TTZ-ZtoQQ-1Jets_TuneCP5_13p6TeV_amcatnloFXFXold-pythia8/RunIII2024Summer24NanoAODv15-150X_mcRun3_2024_realistic_v2-v2/NANOAODSIM'
    dest_dir = '/gv0/Users/bhoh/NanoAODv15/2024'
    preferred_rse = 'T1_US_FNAL_Disk'
    threads = 4  # 멀티 스레드 개수

    # Proxy 환경 변수 확인 (보안 및 인증 에러 방지)
    if 'X509_USER_PROXY' not in os.environ:
        print("❌ [오류] X509_USER_PROXY 환경 변수가 설정되지 않았습니다.")
        print("실행 전 터미널에 다음을 입력하세요: export X509_USER_PROXY=$(voms-proxy-info -path)")
        sys.exit(1)

    print(f"🔍 [단계 1] 데이터셋 메타데이터 조회 중...\n데이터셋: {dataset_name}")
    
    # 2. Rucio Client 초기화
    did_client = DIDClient()
    download_client = DownloadClient()

    # 3. 데이터셋 내의 파일 리스트(LFN) 가져오기
    # CLI의 'rucio list-files'와 동일하게 작동하며, generator 형태로 반환됨
    try:
        files = list(did_client.list_files(scope=dataset_scope, name=dataset_name))
    except Exception as e:
        print(f"❌ [오류] 파일 리스트를 가져오는 데 실패했습니다: {e}")
        sys.exit(1)

    if not files:
        print("⚠️ 다운로드할 파일이 없습니다.")
        sys.exit(0)

    print(f"✅ 총 {len(files)}개의 파일을 찾았습니다.")
    print("📦 [단계 2] 다운로드 작업(Item) 준비 중...")

    # 4. 다운로드할 아이템 리스트(Dictionary) 구성
    download_items = []
    for f in files:
        did_str = f"{f['scope']}:{f['name']}"
        item = {
            'did': did_str,
            'base_dir': dest_dir,
            'no_subdir': True,
            'rse': preferred_rse       # T1_US_FNAL_Disk 사이트에서 강제 다운로드
        }
        download_items.append(item)

    # 5. 멀티 스레드로 병렬 다운로드 실행
    print(f"🚀 [단계 3] {threads}개의 스레드로 병렬 다운로드를 시작합니다 (대상: {preferred_rse})...")
    
    try:
        # DownloadClient가 내부적으로 스레드 풀을 만들어 알아서 처리합니다.
        download_client.download_dids(download_items, num_threads=threads)
        print("\n🎉 모든 파일 다운로드가 성공적으로 완료되었습니다!")
    except Exception as e:
        print(f"\n❌ [다운로드 중단] 다운로드 중 오류가 발생했습니다:\n{e}")
        # API의 장점: 여기서 실패한 파일만 추려내서 재시도하는 로직을 추가할 수도 있습니다.

if __name__ == "__main__":
    main()
