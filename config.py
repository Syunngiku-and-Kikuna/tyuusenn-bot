class Roles():
    rsl1: int = 1
    rsl2: int = 994237636745101342
    rsc1: int = 1011204987365371914
    rsc2: int = 1121958514366087321
    rsc3: int = 1121958514366087321
    rsc4: int = 1263077856867782727
    rsc5: int = 1405855317702606909
    rsc6: int = 1
    rsc7: int = 1
    rsc8: int = 1
    rsc9: int = 1
    rsc10: int = 1
    administrater_role_id: int = 1215981050292080640  # 鯖管理者ロールID


class Channels():
    important_log: int = 1
    nitice: int = 1214606886771494985
    bot_test_oubosyaitirann: int = 1587062496693456906
    bot_test_otosidama: int = 1587056918302556180
    ryokuousyoku_osirase: int = 1587411832304566384
    syunngikusityousya_osirase: int = 979736389405016088


class Categories():
    announcement: int = 1


def load_token() -> str:
    with open("TSTK.txt", "r") as f:
        d = f.read()
    return d


class Config:
    token: str = load_token()
    roles: Roles = Roles()
    channels: Channels = Channels()
    categories: Categories = Categories()
    syunngiku_id: int = 616138475372281859


config = Config()
