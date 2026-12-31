# Semantic Versioning Changelog

## [1.5.5](https://github.com/lpsm-dev/docker-crypto-miner/compare/1.5.4...1.5.5) (2026-12-31)

### :bug: Fix

* **ci:** publish the image only from a release ([#270](https://github.com/lpsm-dev/docker-crypto-miner/issues/270)) ([4254c3a](https://github.com/lpsm-dev/docker-crypto-miner/commit/4254c3a2a9c28eb34fa253f2b26482f3d3eb7c64))

## [1.5.4](https://github.com/lpsm-dev/docker-crypto-miner/compare/1.5.3...1.5.4) (2026-12-30)

### :bug: Fix

* **docker:** install the Alpine security updates in the image ([#269](https://github.com/lpsm-dev/docker-crypto-miner/issues/269)) ([9fbf2a8](https://github.com/lpsm-dev/docker-crypto-miner/commit/9fbf2a8c900691ffb566a52823f1ffe7da82b0cc))

## [1.5.3](https://github.com/lpsm-dev/docker-crypto-miner/compare/1.5.2...1.5.3) (2026-12-30)

### :repeat: CI

* change code ([a8a1115](https://github.com/lpsm-dev/docker-crypto-miner/commit/a8a1115fa57aec4c5978c0025995b1a11ddf1a7a))
* change quality ([5f9d2ab](https://github.com/lpsm-dev/docker-crypto-miner/commit/5f9d2ab846490dd56dfe17bcbef24653c8847400))
* change release ([f4f176d](https://github.com/lpsm-dev/docker-crypto-miner/commit/f4f176d37007c89545ccf5449bb45b243e722233))
* **release:** propose changelog updates for review ([#249](https://github.com/lpsm-dev/docker-crypto-miner/issues/249)) ([1d762d1](https://github.com/lpsm-dev/docker-crypto-miner/commit/1d762d1d12290b8ff8a613c2b9cd7aea47594758))
* **security:** constrain container workflow permissions ([#252](https://github.com/lpsm-dev/docker-crypto-miner/issues/252)) ([9f8c114](https://github.com/lpsm-dev/docker-crypto-miner/commit/9f8c1144b6b64cf14e51638a4a6093c17d35616e))
* update task check pin ([#248](https://github.com/lpsm-dev/docker-crypto-miner/issues/248)) ([9550999](https://github.com/lpsm-dev/docker-crypto-miner/commit/95509999def3bee4f2b965dcc0f4461bd6767fed))
* update task check pin ([#257](https://github.com/lpsm-dev/docker-crypto-miner/issues/257)) ([c74d762](https://github.com/lpsm-dev/docker-crypto-miner/commit/c74d7625a6693af67012b81ad41ff17f22b7d3a4))
* update task check pin ([#265](https://github.com/lpsm-dev/docker-crypto-miner/issues/265)) ([afd2cb4](https://github.com/lpsm-dev/docker-crypto-miner/commit/afd2cb43c9ecc0a35021773341632b970fe65722))

### :memo: Docs

* add an offline contribution path ([#246](https://github.com/lpsm-dev/docker-crypto-miner/issues/246)) ([ee522b7](https://github.com/lpsm-dev/docker-crypto-miner/commit/ee522b74acb47a0e39ad6dbad1a1fca97ff9f1e8))
* align the README with the shared DevKit structure ([#260](https://github.com/lpsm-dev/docker-crypto-miner/issues/260)) ([1e4afa2](https://github.com/lpsm-dev/docker-crypto-miner/commit/1e4afa22f5125770db1342ce1e66cca0243ed001))
* fix stale references in the READMEs ([#262](https://github.com/lpsm-dev/docker-crypto-miner/issues/262)) ([a0079bd](https://github.com/lpsm-dev/docker-crypto-miner/commit/a0079bd67ce3b9bbc7fb64bc63128476a29d33f4))
* **readme:** apply the shared root anatomy ([#261](https://github.com/lpsm-dev/docker-crypto-miner/issues/261)) ([a7b8f43](https://github.com/lpsm-dev/docker-crypto-miner/commit/a7b8f436b9db8a5e34d3b4bb00248b8e523ebd7c))
* rm donations ([8494427](https://github.com/lpsm-dev/docker-crypto-miner/commit/84944271b07c3213ecf1456d4108297cb3e06e57))
* rm empty line ([d117d80](https://github.com/lpsm-dev/docker-crypto-miner/commit/d117d8091c977e00f4b67be3569aaa462bcf5dc7))
* rm empty line ([98c45da](https://github.com/lpsm-dev/docker-crypto-miner/commit/98c45da5ae44dd6addf02d928fe3db038a424189))
* rm empty line ([76e5168](https://github.com/lpsm-dev/docker-crypto-miner/commit/76e5168e9d89507d75ddf54b1bb7d998c54b4259))
* small changes style ([438d26c](https://github.com/lpsm-dev/docker-crypto-miner/commit/438d26c06b506ef3bbad7b8508837088912239ec))

### :sparkles: News

* **ci:** validate commit ranges and changed files with Lefthook ([#250](https://github.com/lpsm-dev/docker-crypto-miner/issues/250)) ([cd51185](https://github.com/lpsm-dev/docker-crypto-miner/commit/cd511856c9c119d74dcba6105fdfb334e2a6098d))

### :bug: Fix

* **ci:** publish the image with the workflow token ([#268](https://github.com/lpsm-dev/docker-crypto-miner/issues/268)) ([3a59287](https://github.com/lpsm-dev/docker-crypto-miner/commit/3a59287c861cce32677a087583681dbfd7b24a9b))
* **deps:** resolve Alpine updates from Docker Hub ([#255](https://github.com/lpsm-dev/docker-crypto-miner/issues/255)) ([82db11b](https://github.com/lpsm-dev/docker-crypto-miner/commit/82db11b6e79f10de0ed7f8a4c3a93c7597c899c2))
* **docker:** drop the broken ARMv6 image and repair Hadolint ([#267](https://github.com/lpsm-dev/docker-crypto-miner/issues/267)) ([514bc0c](https://github.com/lpsm-dev/docker-crypto-miner/commit/514bc0c6628ab15af35d90ed5eaaeb5319a6638b)), closes [#242](https://github.com/lpsm-dev/docker-crypto-miner/issues/242)

### :white_check_mark: Test

* **config:** parse shell entry points and bundled JSON ([#251](https://github.com/lpsm-dev/docker-crypto-miner/issues/251)) ([3c895f3](https://github.com/lpsm-dev/docker-crypto-miner/commit/3c895f3fc7f39452b18d43549f003ec0cce61675))

## [1.5.2](https://github.com/lpsm-dev/docker-crypto-miner/compare/1.5.1...1.5.2) (2024-09-04)


### :bug: Fix

* rm code ([fd6c7a3](https://github.com/lpsm-dev/docker-crypto-miner/commit/fd6c7a3663286876e45173c9524c587cfb32ebb7))

## [1.5.1](https://github.com/lpsm-dev/docker-crypto-miner/compare/1.5.0...1.5.1) (2024-09-04)


### :bug: Fix

* change xmrig version ([1cfcd31](https://github.com/lpsm-dev/docker-crypto-miner/commit/1cfcd31851de6f0e290db7cf227b6593ac5a6061))

## [1.5.0](https://github.com/lpsm-dev/docker-crypto-miner/compare/1.4.0...1.5.0) (2024-09-03)


### :memo: Docs

* add gifs ([6450784](https://github.com/lpsm-dev/docker-crypto-miner/commit/6450784b83c6156267dede68f2744be2ea8ee86e))
* change yoda gif url ([bfe0aa7](https://github.com/lpsm-dev/docker-crypto-miner/commit/bfe0aa7d90acf554b881d0f01038cba6380c218c))
* gif location ([809be33](https://github.com/lpsm-dev/docker-crypto-miner/commit/809be33a2f3972d463a0af364294c3e7c21b2707))
* important section ([317f004](https://github.com/lpsm-dev/docker-crypto-miner/commit/317f0049aa6d8de76ded4d078e2bf3b9af3c2249))
* link refs ([bfe5177](https://github.com/lpsm-dev/docker-crypto-miner/commit/bfe51775fb51e9d5df61bf1ff477828897d98a40))
* small title change ([8ca1971](https://github.com/lpsm-dev/docker-crypto-miner/commit/8ca19711d52efad10793e5eec3c3f4b5f1c988a5))
* update messages ([37d873c](https://github.com/lpsm-dev/docker-crypto-miner/commit/37d873ce3af04fe8d9ddb876739d7bb7a00979dc))


### :sparkles: News

* add commands ([85c7a0e](https://github.com/lpsm-dev/docker-crypto-miner/commit/85c7a0e75cfc34b16ea2d9b424244f1751db62d7))
* add config .yamllint.yml ([bef20c7](https://github.com/lpsm-dev/docker-crypto-miner/commit/bef20c773988bd9aa1958ce80c04e004c93e1eba))
* add devbox ([6746619](https://github.com/lpsm-dev/docker-crypto-miner/commit/674661907d34c91f676f8d4f0b978a18e74a670b))
* add direnv in tool-versions ([dca5c4b](https://github.com/lpsm-dev/docker-crypto-miner/commit/dca5c4bbc04626ca2a947c2a55e1a6b9949e9eaa))
* add file ([7ff41c7](https://github.com/lpsm-dev/docker-crypto-miner/commit/7ff41c7bfc174dc177cfd72e87ed5be88110fe91))
* tf organization ([992fbb5](https://github.com/lpsm-dev/docker-crypto-miner/commit/992fbb567cf5cfc9e9db4f75d2b1ff185735cd0c))


### :bug: Fix

* docker build alpine version 3.15.10 ([7b574c2](https://github.com/lpsm-dev/docker-crypto-miner/commit/7b574c29c591677d0e4493bb652b62af5d2c5a37))
* Dockerfile to reduce vulnerabilities ([89a313d](https://github.com/lpsm-dev/docker-crypto-miner/commit/89a313dc162c37ed31b57abf48cc429e4ac201e7))
* extension file ([f050af6](https://github.com/lpsm-dev/docker-crypto-miner/commit/f050af673ea8371ca4e744b6942c0aa86603ad78))
* no-cache option apk add ([1dd792a](https://github.com/lpsm-dev/docker-crypto-miner/commit/1dd792a484d531b6a4f89565ff35599ca756ce72))
* release.yml ([3f52a37](https://github.com/lpsm-dev/docker-crypto-miner/commit/3f52a370969654e2682d3eb4397471af33af8b19))
* setup taskfile ([d919e03](https://github.com/lpsm-dev/docker-crypto-miner/commit/d919e03b853d98693e08d782838bc27e9c502715))
* setup tf code ([2f87715](https://github.com/lpsm-dev/docker-crypto-miner/commit/2f877159fc44be453cebb1cb6985fdc5c22d43d0))
* setup tool versions ([32380ab](https://github.com/lpsm-dev/docker-crypto-miner/commit/32380ab86f633acc5c47bb7c76ac049b469c6179))
* setup yaml files ([6c5171c](https://github.com/lpsm-dev/docker-crypto-miner/commit/6c5171c63d755288d4ac662f6f5d5d2ba2e5441e))
* update tool-versions ([82ef0ca](https://github.com/lpsm-dev/docker-crypto-miner/commit/82ef0ca4820705eaef65e7f46097c8a59bcf2ccf))
* value secrets ([b481a66](https://github.com/lpsm-dev/docker-crypto-miner/commit/b481a6693faa0617c6b149e960bc431f0e6412c0))
* xmrig to 6.20 and others changes ([0f1d70b](https://github.com/lpsm-dev/docker-crypto-miner/commit/0f1d70bbf99f27016cce70f46d4025e90df65d81))


### :repeat: CI

* call hadolint file ([1c2c53d](https://github.com/lpsm-dev/docker-crypto-miner/commit/1c2c53d426f02478aa8c16338d73400677dde14c))
* change templates and rename files ([0aa6287](https://github.com/lpsm-dev/docker-crypto-miner/commit/0aa6287c528e21a1b82d799c3f79244831425103))
* change va ([5715c77](https://github.com/lpsm-dev/docker-crypto-miner/commit/5715c773cad09e4c5c6747b5d3ae341a74a9f41b))
* identation file ([8c16d72](https://github.com/lpsm-dev/docker-crypto-miner/commit/8c16d7202a285803ffaeb40bdd72eb08ada251c3))
* rename file circle ci ([45535cb](https://github.com/lpsm-dev/docker-crypto-miner/commit/45535cb8b89170b076e32b0258c5a2399c1121dc))

## [1.4.0](https://github.com/lpsm-dev/docker-crypto-miner/compare/1.3.0...1.4.0) (2023-05-03)


### :sparkles: News

* add code of conduct ([e1a2a2e](https://github.com/lpsm-dev/docker-crypto-miner/commit/e1a2a2e4e5035f40398fb62c6c365e7fe4a29aea))
* add kustomize setup ([f5e0ac8](https://github.com/lpsm-dev/docker-crypto-miner/commit/f5e0ac843efdc27aaf6d7bdb03dab351a0f3ed3c))
* add makefile ([dbd754c](https://github.com/lpsm-dev/docker-crypto-miner/commit/dbd754c8f62bdaac2b9e8ce205f9ca00dce80a56))


### :bug: Fix

* Dockerfile to reduce vulnerabilities ([ec4a7b2](https://github.com/lpsm-dev/docker-crypto-miner/commit/ec4a7b2a70855550b5f645f9800785482190cb65))
* Dockerfile to reduce vulnerabilities ([33daa09](https://github.com/lpsm-dev/docker-crypto-miner/commit/33daa0943258ccd338c81b129bc065e354d95a3f))
* kustomize organization ([9a3db21](https://github.com/lpsm-dev/docker-crypto-miner/commit/9a3db21b81bec554993cd2baa1cc389940d9ba67))
* package lock ([a1a372c](https://github.com/lpsm-dev/docker-crypto-miner/commit/a1a372cc045eefa7118eb7e08404752ba036d5d3))
* remove folder ([b13fe8b](https://github.com/lpsm-dev/docker-crypto-miner/commit/b13fe8b447f71178d8148470804909be5058434c))
* remove yarn ([7102f38](https://github.com/lpsm-dev/docker-crypto-miner/commit/7102f38861161a590f6a8814e34db9459f3da450))
* reorganize includes ([40fc3ea](https://github.com/lpsm-dev/docker-crypto-miner/commit/40fc3ea7ceebce073d1f423484f460a489c3cc77))
* run.sh script ([65032d8](https://github.com/lpsm-dev/docker-crypto-miner/commit/65032d8057a661441aa1084be17357ffac1bd318))
* **script:** change lines ([59da95a](https://github.com/lpsm-dev/docker-crypto-miner/commit/59da95a6299eb16530dbe63fc97e7fd87a56663c))
* setup files ([bcdbe62](https://github.com/lpsm-dev/docker-crypto-miner/commit/bcdbe62160481484665d8a70feaf172dee119240))
* terraform setups ([c604ecf](https://github.com/lpsm-dev/docker-crypto-miner/commit/c604ecfef6f2b9b53ba1f9b5c67fcce80de50dd3))
* terraform vars ([b27c6e8](https://github.com/lpsm-dev/docker-crypto-miner/commit/b27c6e80cd46fb746d4142199a2fe9e35461c028))
* tf setup ([feeb0a6](https://github.com/lpsm-dev/docker-crypto-miner/commit/feeb0a62977543fa301e2b52cb66a10772f6237b))
* values helm ([120f3ee](https://github.com/lpsm-dev/docker-crypto-miner/commit/120f3ee47a16c4bad2f9cbbee65416cd3c30bc75))


### :memo: Docs

* add info ([e063d2d](https://github.com/lpsm-dev/docker-crypto-miner/commit/e063d2d141e220640640698c64ae9c0ce7104181))
* add more section ([d09c531](https://github.com/lpsm-dev/docker-crypto-miner/commit/d09c53146e77cb6a5d20bc0714c922d6d1c4ceba))
* add setup style ([167a1dc](https://github.com/lpsm-dev/docker-crypto-miner/commit/167a1dcb39753475f69f75d24f7e5ea82dce4e1c))
* change badge icon ([9a79ce1](https://github.com/lpsm-dev/docker-crypto-miner/commit/9a79ce15399893ccf65dae99f578e80fb8617379))
* change content readme ([65502f2](https://github.com/lpsm-dev/docker-crypto-miner/commit/65502f2abe247d10f9c7938c1dd049e864add0b2))
* change desc ([9181145](https://github.com/lpsm-dev/docker-crypto-miner/commit/9181145de5bad1d5d80dfca6097ebd85ba6411d5))
* change readme ([93eb95e](https://github.com/lpsm-dev/docker-crypto-miner/commit/93eb95ed6cddd7578a67d32b82aef8ca88d355ee))
* fix call link here ([9e3cc50](https://github.com/lpsm-dev/docker-crypto-miner/commit/9e3cc50d01210d9ab286fadbeca3230a1667864e))
* image size ([d320980](https://github.com/lpsm-dev/docker-crypto-miner/commit/d320980fb7d2ab5fc031d6c3c696ac8f81f0e523))
* remove security mk topic 2 ([8dec243](https://github.com/lpsm-dev/docker-crypto-miner/commit/8dec243f8ff6a7e820eb9a82fc641c9718477f94))
* remove topic ([ce93451](https://github.com/lpsm-dev/docker-crypto-miner/commit/ce934510b0b3ab6ead76d85e4280dce63a457cf1))
* rename image docke ([07b7c80](https://github.com/lpsm-dev/docker-crypto-miner/commit/07b7c8052090eddc843221e429ed998c71a2cf10))
* rename topic ([291187c](https://github.com/lpsm-dev/docker-crypto-miner/commit/291187ce4423d450075b7dfc7b807a0af9868c06))


### :repeat: CI

* fix smr ([3be5497](https://github.com/lpsm-dev/docker-crypto-miner/commit/3be5497fbf89b5d3281a3d7ab45127b2d579b3b7))
* others templates ([b79716d](https://github.com/lpsm-dev/docker-crypto-miner/commit/b79716dfce472ee4245c567303f6b88354431ea0))
* simple empty line ([d12f65c](https://github.com/lpsm-dev/docker-crypto-miner/commit/d12f65cc702521c3fec11112dfd81b1e0a511bb9))

## [1.3.0](https://github.com/ci-monk/docker-crypto-miner/compare/1.2.0...1.3.0) (2023-02-22)


### :bug: Fixes

* call script and run ([4849f57](https://github.com/ci-monk/docker-crypto-miner/commit/4849f57031144c2fc98ee9bbdbdc82356381ba67))
* circle ci location ([bea75f7](https://github.com/ci-monk/docker-crypto-miner/commit/bea75f701e56c3dbe521b6e69a7f821cb477d8eb))
* helm-docs readme ([a392ab8](https://github.com/ci-monk/docker-crypto-miner/commit/a392ab883db20309dfc2b1ff33b258da89678b9a))
* image path ([67449fc](https://github.com/ci-monk/docker-crypto-miner/commit/67449fc4388f7b87c9071d912b6db6961df9f3ef))
* job syntax running when ([a8a128c](https://github.com/ci-monk/docker-crypto-miner/commit/a8a128c20d41d80f9533332b365feba1de2dbc22))
* run script ([002d127](https://github.com/ci-monk/docker-crypto-miner/commit/002d12768abe0a2aa433caec0040f413890694d6))
* script circle ci ([e00d79e](https://github.com/ci-monk/docker-crypto-miner/commit/e00d79ee591b9d6f25015d87a27c9e2658f78a43))
* setup kubernetes resources and configs ([e9f15b3](https://github.com/ci-monk/docker-crypto-miner/commit/e9f15b373323e553c997b80ada8ff64e3086e414))
* syntax circle ci ([6118d25](https://github.com/ci-monk/docker-crypto-miner/commit/6118d25e8989ac2ed099768d9c341d88aca62e06))
* timeout circle ci ([4cfca33](https://github.com/ci-monk/docker-crypto-miner/commit/4cfca3323dc62702301850260de5b0c4ccaba162))


### :sparkles: News

* add circle ci folder ([c86ee42](https://github.com/ci-monk/docker-crypto-miner/commit/c86ee421b86a5b2a9367b35c6b0600573b234835))
* add images ([cae422a](https://github.com/ci-monk/docker-crypto-miner/commit/cae422ab52ca0d791bdd9b1298a8460aeef2b444))


### :memo: Docs

* back buttom url ([8fc1a68](https://github.com/ci-monk/docker-crypto-miner/commit/8fc1a68c2c9ea208d9d43619aaae8ebc6b32a679))
* chance principal desc ([1a6e0f8](https://github.com/ci-monk/docker-crypto-miner/commit/1a6e0f8764f8d5886dc71aa56a4991f3987604a5))
* change message ([7c9fb0c](https://github.com/ci-monk/docker-crypto-miner/commit/7c9fb0c42ecc433fd23e6fe46a810ea50e65a0d3))
* change name ([b476961](https://github.com/ci-monk/docker-crypto-miner/commit/b476961d33f791beb0c4d0728fa74b16a680dd01))
* change urls ([d3ffa40](https://github.com/ci-monk/docker-crypto-miner/commit/d3ffa407e27d610f9cfecd544d32c6699fcbf9e9))
* menu options ([a242f27](https://github.com/ci-monk/docker-crypto-miner/commit/a242f27527d0697b3c858f1f19b2342ebe17abd6))
* remove info ([6b2d578](https://github.com/ci-monk/docker-crypto-miner/commit/6b2d578002d62ec5f52c17ac914ed187016fe946))
* remove topics ([dd58254](https://github.com/ci-monk/docker-crypto-miner/commit/dd58254793b5c78471b72d471ac9e278c0b9d639))
* resize image ([f12b758](https://github.com/ci-monk/docker-crypto-miner/commit/f12b758fdde93bed4f0f67e9f1c8736de1ee0741))


### :repeat: CI

* change name ([ba83df0](https://github.com/ci-monk/docker-crypto-miner/commit/ba83df02adfb3b956d9c870334a27ba0d0a632da))

## [1.2.0](https://github.com/ci-monk/docker-crypto-miner/compare/1.1.0...1.2.0) (2023-02-21)


### :memo: Docs

* call image ([33920f3](https://github.com/ci-monk/docker-crypto-miner/commit/33920f3281e94d85eb75a0a99e2e98d06dfcb87a))
* change things ([f99a8b8](https://github.com/ci-monk/docker-crypto-miner/commit/f99a8b81dbe54805db9b553e55ea4e83aba32792))
* final changes ([eeb2e14](https://github.com/ci-monk/docker-crypto-miner/commit/eeb2e14de39c4ad46fd319bd7504429c1f404507))
* fix alt ([2e96771](https://github.com/ci-monk/docker-crypto-miner/commit/2e9677182fb750f0797b5ab618427954f308c72d))
* fix gif url ([e89687c](https://github.com/ci-monk/docker-crypto-miner/commit/e89687c40c0423ea5e9cb06590208f27b5baee4f))
* remove link ([030f425](https://github.com/ci-monk/docker-crypto-miner/commit/030f425122531061ebe7f85bc8175f00f9fa24ac))
* remove topics ([7117800](https://github.com/ci-monk/docker-crypto-miner/commit/7117800dd5f1941e6dc3b5cf56b06cc859b9b658))


### :sparkles: News

* add empty double quotes ([f9c81b9](https://github.com/ci-monk/docker-crypto-miner/commit/f9c81b98c4c56d48c9eb72a6ba2da95dccd30f17))
* add file ([9fc79fa](https://github.com/ci-monk/docker-crypto-miner/commit/9fc79faa269fd9f77c47b8f6a7c90c77a6e7413d))


### :bug: Fixes

* change gitleaks config ([94720a1](https://github.com/ci-monk/docker-crypto-miner/commit/94720a1202f334cea2f96af662e16af0cfc88564))
* change gitleaks setup ([47b7af4](https://github.com/ci-monk/docker-crypto-miner/commit/47b7af4505993ae8386fc93d3e52e59a05413416))
* dependencies package ([8ab520c](https://github.com/ci-monk/docker-crypto-miner/commit/8ab520c8b307f70a281c159aeea68bf9baa4aaff))
* docker-compose and dockerfile setup ([7518264](https://github.com/ci-monk/docker-crypto-miner/commit/751826456416375c4c05f744f9507fae8004a858))
* dockerfile and build ([693b70b](https://github.com/ci-monk/docker-crypto-miner/commit/693b70b36d038489d5c0d70d35ee46fe8b149e73))
* gitpod tag image ([10f90b7](https://github.com/ci-monk/docker-crypto-miner/commit/10f90b7d9319340e6442ff4e2e7db4274b393c59))
* kubernetes incidents in manifets snyk ([7543ca8](https://github.com/ci-monk/docker-crypto-miner/commit/7543ca8ad0f9b4c16db496567a9e388b20fefef4))
* kubernetes manifests and helm ([bb2c87b](https://github.com/ci-monk/docker-crypto-miner/commit/bb2c87bbd8dd3916b08e21e781d434ff0e29f4fd))
* package.json formatter ([eea9cb5](https://github.com/ci-monk/docker-crypto-miner/commit/eea9cb5c69d035de5a5c9947f4c5a3d93336a85b))
* package.json versions ([a4b74d3](https://github.com/ci-monk/docker-crypto-miner/commit/a4b74d338d6f2d4450adbf09d8afdc10c2149ca5))
* remove dependabot ([416b3ed](https://github.com/ci-monk/docker-crypto-miner/commit/416b3ed9bc468d589a59de6fbc1c9c6337644045))
* remove files, change readme and rename folder ([35e5b27](https://github.com/ci-monk/docker-crypto-miner/commit/35e5b271f606437c484b3c820b56423f171b0e4f))
* rename cmake flags name ([50ac914](https://github.com/ci-monk/docker-crypto-miner/commit/50ac9147369202ddcb9559cce7f892ccffc8305f))
* setups files ([c413fa9](https://github.com/ci-monk/docker-crypto-miner/commit/c413fa9de4e640f2142384358f14124d497c190d))
* var -DBUILD_STATIC=ON ([313539d](https://github.com/ci-monk/docker-crypto-miner/commit/313539d9a563c2ece3dc4a761818bdeaa022ac85))
* workflows github ([ee9fe3e](https://github.com/ci-monk/docker-crypto-miner/commit/ee9fe3e1fbd4459fb87334d9bdd2316646a32b4c))

## [1.1.0](https://github.com/lpmatos/docker-crypto-miner/compare/1.0.0...1.1.0) (2022-01-08)


### :memo: Docs

* add basic k8s, tf and helm explain ([d7cbbb0](https://github.com/lpmatos/docker-crypto-miner/commit/d7cbbb07f180fa20360e6cd910b656a9c6562923))
* add description ([704f5bb](https://github.com/lpmatos/docker-crypto-miner/commit/704f5bb673e038fc379002b8e37dcdde93eeef09))
* add helm readme ([0359909](https://github.com/lpmatos/docker-crypto-miner/commit/0359909fee5e56596e9f97f14fb1ba7d3f706e14))
* add inspirations ([852bd7e](https://github.com/lpmatos/docker-crypto-miner/commit/852bd7eeb4a8c193af7392943eb24d771eac04ac))
* add randonx in description message ([f136666](https://github.com/lpmatos/docker-crypto-miner/commit/f136666b4c94603f0fb5f1e5edfb9f2b20b9eaa1))
* add readme in infra folder ([53df8c9](https://github.com/lpmatos/docker-crypto-miner/commit/53df8c9362e9c48194b9bffdb2269e2864d80492))
* add security topic and menu options ([58decb8](https://github.com/lpmatos/docker-crypto-miner/commit/58decb8e78d8bb8fba58925e2a605e124a717a10))
* change description ([c1e1dd9](https://github.com/lpmatos/docker-crypto-miner/commit/c1e1dd99d005514ea04be41d34bdaa3f29fb24be))
* change donation message ([ee7cb2f](https://github.com/lpmatos/docker-crypto-miner/commit/ee7cb2f23a0a409d7ba7dc212018199141e111b1))
* correct if word ([3daa59e](https://github.com/lpmatos/docker-crypto-miner/commit/3daa59e6c869326f6a501021668bafc71e0fe66e))
* fix back btn ([c159caa](https://github.com/lpmatos/docker-crypto-miner/commit/c159caa6749e6bf6808e63c6c30f73d46ad99b31))
* fix location inspirations ([4a110fc](https://github.com/lpmatos/docker-crypto-miner/commit/4a110fc0e137d2ba4491d7635ebab3c4fb86e716))
* fix random-x name ([47b89f1](https://github.com/lpmatos/docker-crypto-miner/commit/47b89f1fd3bc2583ab6398ee0075ae8ee282778b))
* fix title message ([f81d616](https://github.com/lpmatos/docker-crypto-miner/commit/f81d616130018e1d9e42456485b69ebce92c4b4a))
* new command docker to show logs ([f436182](https://github.com/lpmatos/docker-crypto-miner/commit/f436182f68f85a1d7a4ee6c83ef9f709adc8f2d9))
* remove cpu reference ([d5d0761](https://github.com/lpmatos/docker-crypto-miner/commit/d5d0761b905beea12145914fbc1966e10863c7a0))
* thanks [@rundqvist](https://github.com/rundqvist) ([cf59482](https://github.com/lpmatos/docker-crypto-miner/commit/cf5948282b18a223504d3fcca8cc0d5d430e6093))
* translate everything to english ([76683d3](https://github.com/lpmatos/docker-crypto-miner/commit/76683d3ab4f9f3c651976da4af044b50022d0c60))


### :repeat: CI

* add -DWITH_HWLOC=OFF ([9c68639](https://github.com/lpmatos/docker-crypto-miner/commit/9c68639a7baa5eda2582708b1423e37432d0e077))
* add dockle step ([08dea49](https://github.com/lpmatos/docker-crypto-miner/commit/08dea49940e4a1096fa4b20c8b7ac8c0e0cf069f))
* change version step dockle ([a08ab14](https://github.com/lpmatos/docker-crypto-miner/commit/a08ab14c3ba9997fab242753638a5fd3e3f9d6f8))
* only linux/amd64,linux/arm64,linux/ppc64le build ([f47d5d6](https://github.com/lpmatos/docker-crypto-miner/commit/f47d5d6edcebbf9b9bce65543d7f0c9dfc16d69b))
* remove arm - amymy ([4ee0344](https://github.com/lpmatos/docker-crypto-miner/commit/4ee03445efeb44dba5fd2d404a226c5d0fc608ad))
* remove dockle step ([2178ab0](https://github.com/lpmatos/docker-crypto-miner/commit/2178ab0f5c48873ff8d32dbe4b8e88a6bfd14568))
* resolve build plataforms ([5133098](https://github.com/lpmatos/docker-crypto-miner/commit/5133098a9c290a0462bf091a027c97081e6a111b))
* test arch amd64 build ([1020cf0](https://github.com/lpmatos/docker-crypto-miner/commit/1020cf0027a21a69a9999ee993363c9d82285811))
* test build only in amd ([8410f68](https://github.com/lpmatos/docker-crypto-miner/commit/8410f6882c78fa701d5fc30e372abc362417bb07))


### :sparkles: News

* add build script ([6a6d43e](https://github.com/lpmatos/docker-crypto-miner/commit/6a6d43e1e696ebbe3eaa725606f6a9741eb339eb))
* add chwon xmrig copy ([7756b78](https://github.com/lpmatos/docker-crypto-miner/commit/7756b7806d01cc57f782944f22316476daaa82a1))
* add helm-docs gitpod ([660b9b8](https://github.com/lpmatos/docker-crypto-miner/commit/660b9b89023eeaa5280e6bbaeebc9046062ee0f5))
* add install terraform gitpod, setup scripts and readme ([71982e6](https://github.com/lpmatos/docker-crypto-miner/commit/71982e6f1cae6a259267616b241c30d881ebf4e4))
* add mult plataform build ([2303151](https://github.com/lpmatos/docker-crypto-miner/commit/2303151ca543aa1d7317da60d414df190305cbd8))
* add new build vars to test comp time ([41ea791](https://github.com/lpmatos/docker-crypto-miner/commit/41ea79172aa9ac380129c1a7e752fe122f387a11))
* add new params to xmrig build ([244e352](https://github.com/lpmatos/docker-crypto-miner/commit/244e352d77788ea881ed1e213f24fa33db1378c5))
* add package libuv-dev ([471681f](https://github.com/lpmatos/docker-crypto-miner/commit/471681fa27f531c969c0ed7637ed9e4331862715))
* add var XMRIG_BUILD_EXTRA_ARGS ([aeca91e](https://github.com/lpmatos/docker-crypto-miner/commit/aeca91ea6deec163739d6e6c5ab16243184848f4))
* flow conditionals arch ([a5f5af5](https://github.com/lpmatos/docker-crypto-miner/commit/a5f5af54b71dfde602002d10da1f760bcd4cb61e))
* more dependencies in dockerfile install apk build ([58bb80b](https://github.com/lpmatos/docker-crypto-miner/commit/58bb80b989c3ef7f1fe644e91950b7fd36ae82c3))


### :bug: Fixes

* alpine image and var build ([f9c5d18](https://github.com/lpmatos/docker-crypto-miner/commit/f9c5d18f61974a54dc0e16ac0a4a251b4aa04ebb))
* arm64 setup ([cf3c6b5](https://github.com/lpmatos/docker-crypto-miner/commit/cf3c6b5f1309d412e077de93dc3620da295a3915))
* call arch var ([4adba30](https://github.com/lpmatos/docker-crypto-miner/commit/4adba30e3cedde8523a31622b0f3fa25ec07dd45))
* call xmrig build extra args ([985eb70](https://github.com/lpmatos/docker-crypto-miner/commit/985eb70814ebe1a4ee4a7ddc3454664263f3b9d1))
* change bash ([93ead0c](https://github.com/lpmatos/docker-crypto-miner/commit/93ead0c26be64a8d9f572a00b8cbf4e80bd5cb88))
* change check arch in dockerfile ([8c1914f](https://github.com/lpmatos/docker-crypto-miner/commit/8c1914fe3d3e14d36bd3e99ecf5917a447ea7669))
* change plataforms ([f78a5ae](https://github.com/lpmatos/docker-crypto-miner/commit/f78a5aed58d0b164a610b01afe6b7db13ca18753))
* declaration of xmrig build extra args ([8357652](https://github.com/lpmatos/docker-crypto-miner/commit/8357652bd3e3ba4ca2ad19e216e1aa139325e547))
* dockerfile call from image ([9ecb8d3](https://github.com/lpmatos/docker-crypto-miner/commit/9ecb8d3da0e3e792c602077cc67df19b4ec5831f))
* end line command ([052d9af](https://github.com/lpmatos/docker-crypto-miner/commit/052d9af73ae5f5152f146d144dee23283cacc5b8))
* export var check arch ([175112e](https://github.com/lpmatos/docker-crypto-miner/commit/175112e6420550735bf3e1398e95f31a9a5dceaa))
* flow check arch ([0af903a](https://github.com/lpmatos/docker-crypto-miner/commit/0af903a5e94d63d80a683875616cf4d95683242a))
* plataforms and if dockerfile ([f2623bd](https://github.com/lpmatos/docker-crypto-miner/commit/f2623bdab171859ee052252d2eaddebe499d6ff4))
* remove args build xmrig and flow check arch ([455520a](https://github.com/lpmatos/docker-crypto-miner/commit/455520a22624191d9744a813c90723e5c503886a))
* remove dummy char ([b2640a0](https://github.com/lpmatos/docker-crypto-miner/commit/b2640a0eae032b2530437814e34a6d6cc90ec0b4))
* remove linux 386 ([5b1492d](https://github.com/lpmatos/docker-crypto-miner/commit/5b1492da1a397d3fb1ce3d587e10fa4ce356bae3))
* remove some build args in script ([270f466](https://github.com/lpmatos/docker-crypto-miner/commit/270f466d3902ca83410b447d1eac4d0f2ac38133))
* remove some build args xmrig ([22b285d](https://github.com/lpmatos/docker-crypto-miner/commit/22b285d13ea306ea0fb3143061ac4059706f58c3))
* remove var build ([45cdae8](https://github.com/lpmatos/docker-crypto-miner/commit/45cdae887e32735066ad58358c0a14c42b0a7b62))
* rename infra folder ([ac47179](https://github.com/lpmatos/docker-crypto-miner/commit/ac47179815c417ae4bd498db3e8aced3518434ca))
* rename script docs to gen-docs ([ce90c23](https://github.com/lpmatos/docker-crypto-miner/commit/ce90c2350e12d31a38e748501bc840abb53bda0a))
* reorganize folder and scripts ([9b55694](https://github.com/lpmatos/docker-crypto-miner/commit/9b55694c13e6c188a3fd6a6b5b1db7009ab4e5ad))
* rollback var -DWITH_HWLOC=OFF ([e4b0a3e](https://github.com/lpmatos/docker-crypto-miner/commit/e4b0a3eaedf69d6d84ed607dd9e305b13d17d67d))
* test ppc64le ([04a891d](https://github.com/lpmatos/docker-crypto-miner/commit/04a891d6b59f8e7108134d6eb0f692b7cd658a38))
* timeout build ([d1125ab](https://github.com/lpmatos/docker-crypto-miner/commit/d1125abd2f8bfd849cd5498ce551cbc4792446db))

## 1.0.0 (2022-01-06)


### :sparkles: News

* add dotenv example ([5afa298](https://github.com/lpmatos/docker-crypto-miner/commit/5afa2981c514be0b3ed6634975c2d39e0c5c49ad))
* initial project commit ([5c3ab85](https://github.com/lpmatos/docker-crypto-miner/commit/5c3ab8502d55d3fcb61c02a71b17522eb5c5a4b2))


### :bug: Fixes

* change to MIT license ([9fb9129](https://github.com/lpmatos/docker-crypto-miner/commit/9fb91292d46909b6a26a082b7e85f47a1447f675))
* example docker run command ([5420ca2](https://github.com/lpmatos/docker-crypto-miner/commit/5420ca22acf16989b226d1f9ce23ebbf658c9dbd))


### :memo: Docs

* add donations ([2b8d042](https://github.com/lpmatos/docker-crypto-miner/commit/2b8d0429cccdf0ac112f8115736be43cc33de7e5))
* add please consider donate xmrig team ([e80ae52](https://github.com/lpmatos/docker-crypto-miner/commit/e80ae527d381e218891ef106a9bc19052816989d))
* centralize wallet address ([bc44cdd](https://github.com/lpmatos/docker-crypto-miner/commit/bc44cdd9f7bc2e752457635276ebd6c9a4031200))
