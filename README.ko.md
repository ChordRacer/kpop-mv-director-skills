# kpop-mv-director-skills

**노래 정보 한 장으로, 실사 촬영본과 섞어 편집할 수 있는 블록버스터급 K-POP 뮤직비디오 프롬프트를 만듭니다.**

AI 영상을 위한 촬영감독(DP)의 두뇌입니다. 곡, 멤버, 콘셉트, 레퍼런스를 YAML 파일 하나에 적으면, 스킬이 **Seedance 2.5**용 멀티샷 프롬프트(곡 구간당 1개) 또는 **Veo, Kling, Higgsfield**용 짧은 독립 클립 프롬프트로 바꿔 줍니다.

제작 **AK** ([@allkillmusic](https://www.instagram.com/allkillmusic)) · 관리 **WAWA Culture&Contents**

[English README](README.md) · 버전 **0.2** · [변경 기록](CHANGELOG.md)

| metallic-cyber | oriental-modern |
|---|---|
| ![metallic-cyber](examples/demo-clips/metallic-cyber-demo.gif) | ![oriental-modern](examples/demo-clips/oriental-modern-demo.gif) |
| **dreamcore-surreal** | **y2k-analog** |
| ![dreamcore-surreal](examples/demo-clips/dreamcore-surreal-demo.gif) | ![y2k-analog](examples/demo-clips/y2k-analog-demo.gif) |

<sub>프리셋마다 4초짜리 Seedance 2.5 데모 영상입니다. 각 영상은 프리셋의 룩 테스트 이미지에서 시작합니다(오리지널 캐릭터). 이미지와 프롬프트는 [examples/look-tests](examples/look-tests/README.md), 영상 프롬프트와 테스트에서 배운 점은 [examples/demo-clips](examples/demo-clips/README.md)에 있습니다.</sub>

| AK의 다른 작업: Chrome Shot | AK의 다른 작업: Girl Crush |
|---|---|
| ![Chrome Shot](assets/more-work/chrome-shot.gif) | ![Girl Crush](assets/more-work/girl-crush.gif) |

<sub>이 프로젝트의 프롬프트와 별개로 만든 AK의 다른 AI 뮤직비디오 작업입니다. 전체 영상은 인스타그램 [@allkillmusic](https://www.instagram.com/allkillmusic)에서 볼 수 있습니다.</sub>

---

## 무엇이 다른가요

- **엔진이 실제로 알아듣는 레퍼런스 연결:** `@member_1` 같은 이름을 Seedance의 업로드 순서 번호(`Image 1`, `Video 2`, `Audio 1`)와 연결 문장으로 바꿉니다.
- **곡 시간 → 블록 시간 자동 변환:** 가사 타임스탬프는 곡 기준으로 쓰고, 프롬프트에는 BPM 마디에 맞춘 블록 기준 샷 시간이 들어갑니다.
- **안티-CG 문장 규칙:** 프리셋마다 `literalize` 사전이 "chrome", "ethereal", "cyber" 같은 추상어를 실제로 만들고 조명할 수 있는 표현으로 바꿉니다. 효과는 실제 특수효과처럼 쓰되 장비 이름은 쓰지 않습니다. 장비 이름을 쓰면 엔진이 그 장비를 화면에 그려 넣기 때문입니다.
- **실제 K-POP MV 같은 컷 구성:** 비트에 맞춘 하드컷, 퍼포먼스 컷 사이의 인서트(상징적인 소품, 짧은 상황, 다른 멤버 클로즈업). 원테이크는 요청할 때만 씁니다.
- **K-POP 연출 로직:** 킬링 파트, 태그로 지정한 구간의 클로즈업에서만 하는 립싱크(와이드 컷은 립싱크하지 않음), 대형, 랩, 백업 댄서가 있는 솔로, 밴드, 대인원 그룹의 포커스 멤버까지 다룹니다.
- **검증 도구:** `tools/validate.py`가 생성 전에 잘못된 레퍼런스, 요청당 한도 초과, 시간 공백, 알 수 없는 태그를 잡아냅니다.

## 빠른 시작

검증 도구를 쓰려면 Python 3.10 이상이 필요합니다.

```bash
git clone https://github.com/ChordRacer/kpop-mv-director-skills.git
cd kpop-mv-director-skills
pip install -r requirements.txt

cp templates/song-input.yaml my-song.yaml   # 템플릿 복사 후 수정
python tools/validate.py my-song.yaml        # 검증
```

그다음 `skills/03-prompt-builder/SKILL.md`를 Claude 스킬로 추가하거나, 채팅에 SKILL.md와 YAML, 프리셋 JSON을 함께 첨부해서 *"my-song.yaml의 BLK_03을 Seedance 프롬프트로 만들어줘"*라고 요청하세요.

검증은 꼭 프롬프트 빌드 전에 돌려 주세요. 파일을 첨부한 채팅에서는 검증 도구를 실행할 수 없어서, YAML을 눈으로만 점검하게 됩니다.

완성 예시는 [`examples/BLK_03-seedance-2.5.md`](examples/BLK_03-seedance-2.5.md)에 있습니다. 새 채팅에서 빌드하고 Seedance 2.5로 실제 생성까지 검증한 예시입니다.

## 스킬이 정하는 것, 사용자가 정하는 것

**스킬이 항상 지켜 주는 것:** 엔진이 깨지거나 AI 티가 나지 않게 하는 규칙입니다. 레퍼런스 연결, 곡 시간 → 블록 시간 변환, 장비·도구 이름 금지, 얼굴이 보이는 조명, 정확한 멤버 수, 슬로모션과 보컬이 겹치지 않게 하기, 클로즈업에서만 립싱크.

**사용자가 YAML에서 정하는 것:**

| 무엇 | 어디서 |
|---|---|
| 멤버, 인원수, 외모, 액세서리 착용 위치 | `track_info.member_count`, 캐릭터 `notes` |
| 누가, 언제 립싱크할지 | 가사 태그 `[LIP-SYNC]` / `[RAP]`와 괄호 안의 가수 |
| 인서트 | 블록별 `inserts` (나머지는 프리셋의 `insert_ideas`로 채움) |
| 컷 수와 가장 짧은 컷 길이 | 블록별 `generation_rhythm`, 곡 전체는 `look_overrides` |
| 정확한 컷 길이·순서, 원테이크 | `director_note`(가장 먼저 따름), `long_take: true` |
| 카메라 움직임과 렌즈 | 블록별 `camera_rig`, `lens_choice` |
| 룩 | `concept_preset`, 그다음 `look_overrides` |

**엔진의 랜덤성은 아무도 통제할 수 없습니다.** 같은 프롬프트로도 생성할 때마다 결과가 다릅니다. 블록마다 2~3번 생성해서 가장 좋은 테이크를 고르세요.

## 저장소 구조

```
templates/song-input.yaml          곡, 멤버, 레퍼런스, 타임라인
presets/*.json                     콘셉트 룩 (광학, 질감, 색, 리그, 태그 처리)
presets/_template.json             새 콘셉트를 만들 때 여기서 시작
skills/03-prompt-builder/SKILL.md  프롬프트 빌더 (Claude 스킬 형식)
schemas/*.schema.json              입력과 프리셋의 JSON 스키마
tools/validate.py                  생성 전 검증 도구
examples/look-tests/               프리셋별 이미지 1장과 정확한 프롬프트
examples/demo-clips/               프리셋별 4초 데모 영상과 정확한 프롬프트
examples/                          완성된 Seedance 블록 예시 (BLK_03)
assets/more-work/                  제작자의 다른 작업 (이 페이지 상단에 표시)
refs/                              내 레퍼런스 파일 (git에 올라가지 않음)
```

## 프리셋

| 프리셋 | 콘셉트 | 화면비 | 킬링 파트 처리 |
|---|---|---|---|
| `metallic-cyber` | 쇠맛 인더스트리얼 블록버스터 | 2.39:1 | 로봇암 휩, 제스처 슬로모션 |
| `oriental-modern` | 한옥, 불과 비의 네오 트래디셔널 | 2.39:1 | 한복 소매 궤적을 따라가는 로봇암 |
| `dreamcore-surreal` | 실제 폐수영장 로케이션, 파스텔 필름 | 16:9 | 느린 푸시인, 거의 정지, 하이라이트 번짐 |
| `y2k-analog` | 슈퍼 8mm 호텔 수영장, 80년대 디퓨전 글로우 | 16:9 | 핸드헬드 스냅 줌 + 점프 컷 |

## 이미지 모델

룩 테스트, 캐릭터 시트, 키프레임은 프롬프트 한 번으로 만드는 스틸 이미지로 생성합니다(빌더 Mode C). `production_specs.image_model`로 모델을 고르거나, 비워두면 프리셋의 추천 모델을 씁니다.

| 모델 | 강점 | 예시 이미지에 사용 |
|---|---|---|
| `soul_cinematic` (Soul Cinema) | 필름 질감과 시네마틱한 색이 가장 강함 | metallic-cyber, oriental-modern, dreamcore-surreal |
| `nano_banana_3` (Nano Banana 3) | 멤버, 자세, 관절의 일관성이 가장 좋음 | y2k-analog |
| `gpt_image_2_6` (GPT Image 2.6) | 선택용. 낮은 카메라 앵글에 안전 필터가 엄격함 | 사용 안 함 |

프리셋마다 `image_generation.example_prompt`에 예시 이미지를 만든 프롬프트가 그대로 들어 있어서 바로 다시 쓸 수 있습니다.

## 엔진 호환성

| 엔진 | 방식 | 요청당 레퍼런스 | 상태 |
|---|---|---|---|
| Seedance 2.5 | 멀티샷, 블록당 4–30초 | 이미지 30 / 영상 10 / 오디오 10 | 4초 단일 샷 데모와 24초 멀티샷 블록(BLK_03) 테스트 완료(2026년 12월) |
| Veo | 독립된 짧은 클립 | 해당 없음 (텍스트 묘사) | 미테스트 |
| Kling | 독립된 짧은 클립 | 해당 없음 (텍스트 묘사) | 미테스트 |
| Higgsfield | 독립된 짧은 클립 | 해당 없음 (텍스트 묘사) | 미테스트 |

테스트 결과 제보를 환영합니다. 엔진, 날짜, 블록, 결과를 GitHub 이슈로 남겨 주세요.

## 책임 있는 사용

- **초상:** 모든 캐릭터 레퍼런스는 오리지널 캐릭터이거나 동의한 출연자여야 합니다. 허락 없이 실존 아티스트를 흉내 내는 데 쓰지 마세요.
- **음원:** 본인이 소유했거나 라이선스를 받은 음원만 쓰세요. 저작권이 있는 곡이나 MV 영상을 이 저장소에 올리지 마세요.
- **표기:** AI 생성 영상을 공개할 때는 플랫폼의 AI 콘텐츠 표기 규칙을 따르세요.

## 로드맵

- `01 song-analyzer`: 음원에서 구간, 마디, 에너지 추출
- `02 shot-planner`: 곡 분석을 바탕으로 `timeline` 블록과 리그 구성 제안
- 프리셋 추가 (기여 환영)
- 모든 프리셋과 엔진의 테스트 기록

## 기여하기

새 프리셋이 가장 쉬운 기여 방법입니다. `presets/_template.json`을 복사하고 `python tools/validate.py --presets`로 검사한 뒤 Pull Request를 보내 주세요. 자세한 내용은 [CONTRIBUTING.md](CONTRIBUTING.md)를 참고하세요.

## 라이선스

Copyright (c) 2026 WAWA Culture&Contents

코드(`tools/`, `schemas/`)는 [MIT](LICENSE), 프리셋·스킬·템플릿·문서는 [CC BY 4.0](LICENSE-docs.md)입니다.

## 문의

이 프로젝트는 **AK**가 만들고 **WAWA Culture&Contents**가 관리합니다.
새 작업과 테스트 영상은 인스타그램에서 볼 수 있어요: [@allkillmusic](https://www.instagram.com/allkillmusic)
라이선스, 제휴 등 문의: **contact@wawacnc.com**
버그, 테스트 결과, 프리셋 아이디어는 GitHub 이슈로 남겨 주세요.
