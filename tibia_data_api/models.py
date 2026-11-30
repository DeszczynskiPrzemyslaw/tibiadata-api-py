from pydantic import BaseModel, ConfigDict
from typing import Optional


class Api(BaseModel):
    model_config = ConfigDict(extra="ignore")
    commit: Optional[str] = None
    release: Optional[str] = None
    version: Optional[int] = None


class Status(BaseModel):
    model_config = ConfigDict(extra="ignore")
    error: Optional[int] = None
    http_code: Optional[int] = None
    message: Optional[str] = None
    

class Information(BaseModel):
    model_config = ConfigDict(extra="ignore")
    api: Optional[Api] = None
    status: Optional[Status] = None
    tibia_urls: Optional[list[str]] = None
    timestamp: Optional[str] = None
    

class BoostedBoss(BaseModel):
    model_config = ConfigDict(extra="ignore")
    featured: Optional[bool] = None
    image_url: Optional[str] = None
    name: Optional[str] = None


class BoostableBosses(BaseModel):
    model_config = ConfigDict(extra="ignore")
    boostable_boss_list: Optional[list[BoostedBoss]] = None
    boosted: Optional[BoostedBoss] = None
    
    
class BoostableBossesResponse(BaseModel):
    model_config = ConfigDict(extra='ignore')
    boostable_bosses: Optional[BoostableBosses] = None
    information: Optional[Information] = None
    

class OtherCharacter(BaseModel):
    model_config = ConfigDict(extra='ignore')
    deleted: Optional[bool] = None
    main: Optional[bool] = None
    name: Optional[str] = None
    position: Optional[str] = None
    status: Optional[str] = None
    traded: Optional[bool] = None
    world: Optional[str] = None


class AccountBadge(BaseModel):
    model_config = ConfigDict(extra='ignore')
    description: Optional[str] = None
    icon_url: Optional[str] = None
    name: Optional[str] = None
    

class AccountInformation(BaseModel):
    model_config = ConfigDict(extra='ignore')
    created: Optional[str] = None
    loyalty_title: Optional[str] = None
    position: Optional[str] = None
    
    
class Achievement(BaseModel):
    model_config = ConfigDict(extra='ignore')
    grade: Optional[int] = None
    name: Optional[str] = None
    secret: Optional[bool] = None


class Guild(BaseModel):
    model_config = ConfigDict(extra='ignore')
    name: Optional[str] = None
    rank: Optional[str] = None


class CharacterHouse(BaseModel):
    model_config = ConfigDict(extra='ignore')
    houseid: Optional[int] = None
    name: Optional[str] = None
    paid: Optional[str] = None
    town: Optional[str] = None
    

class Character(BaseModel):
    model_config = ConfigDict(extra='ignore')
    account_status: Optional[str] = None
    achievement_points: Optional[int] = None
    comment: Optional[str] = None
    deletion_date: Optional[str] = None
    former_names: Optional[list[str]] = None
    former_worlds: Optional[list[str]] = None
    guild: Optional[Guild] = None
    houses: Optional[list[CharacterHouse]] = None
    last_login: Optional[str] = None
    level: Optional[int] = None
    married_to: Optional[str] = None
    name: Optional[str] = None
    position: Optional[str] = None
    residence: Optional[str] = None
    sex: Optional[str] = None
    title: Optional[str] = None
    traded: Optional[bool] = None
    unlocked_titles: Optional[int] = None
    vocation: Optional[str] = None
    world: Optional[str] = None


class Assist(BaseModel):
    model_config = ConfigDict(extra='ignore')
    name: Optional[str] = None
    player: Optional[bool] = None
    summon: Optional[str] = None
    traded: Optional[bool] = None
    
    
class Killer(BaseModel):
    model_config = ConfigDict(extra='ignore')
    name: Optional[str] = None
    player: Optional[bool] = None
    summon: Optional[str] = None
    traded: Optional[bool] = None


class Death(BaseModel):
    model_config = ConfigDict(extra='ignore')
    assists: Optional[list[Assist]] = None
    killers: Optional[list[Killer]] = None
    level: Optional[int] = None
    reason: Optional[str] = None
    time: Optional[str] = None


class Characters(BaseModel):
    model_config = ConfigDict(extra='ignore')
    account_badges: Optional[list[AccountBadge]] = None
    account_information: Optional[AccountInformation] = None
    achievements: Optional[list[Achievement]] = None
    character: Optional[Character] = None
    deaths: Optional[list[Death]] = None
    deaths_truncated: Optional[bool] = None
    other_characters: Optional[list[OtherCharacter]] = None


class CharacterResponse(BaseModel):
    model_config = ConfigDict(extra='ignore')
    character: Optional[Characters] = None
    information: Optional[Information] = None
    

class Creature(BaseModel):
    model_config = ConfigDict(extra='ignore')
    be_convinced: Optional[bool] = None
    be_paralysed: Optional[bool] = None
    be_summoned: Optional[bool] = None
    behaviour: Optional[str] = None
    convinced_mana: Optional[int] = None
    description: Optional[str] = None
    experience_points: Optional[int] = None
    featured: Optional[bool] = None
    healed: Optional[list[str]] = None
    hitpoints: Optional[int] = None
    image_url: Optional[str] = None
    immune: Optional[list[str]] = None
    is_lootable: Optional[bool] = None
    loot_list: Optional[list[str]] = None
    name: Optional[str] = None
    race: Optional[str] = None
    see_invisible: Optional[bool] = None
    strong: Optional[list[str]] = None
    summoned_mana: Optional[int] = None
    weakness: Optional[list[str]] = None
    
    
class CreatureResponse(BaseModel):
    model_config = ConfigDict(extra='ignore')
    creature: Optional[Creature] = None
    information: Optional[Information] = None
    
    
class BoostedCreature(BaseModel):
    model_config = ConfigDict(extra='ignore')
    featured: Optional[bool] = None
    image_url: Optional[str] = None
    name: Optional[str] = None
    race: Optional[str] = None

    
class CreatureListItem(BaseModel):
    model_config = ConfigDict(extra='ignore')
    featured: Optional[bool] = None
    image_url: Optional[str] = None
    name: Optional[str] = None
    race: Optional[str] = None


class Creatures(BaseModel):
    model_config = ConfigDict(extra='ignore')
    boosted: Optional[BoostedCreature] = None
    creature_list: Optional[list[CreatureListItem]] = None


class CreaturesResponse(BaseModel):
    model_config = ConfigDict(extra='ignore')
    creatures: Optional[Creatures] = None
    information: Optional[Information] = None
    
    
class ContentType(BaseModel):
    model_config = ConfigDict(extra="ignore")
    statistics: Optional[bool] = None
    texts: Optional[bool] = None
    tools: Optional[bool] = None
    wiki: Optional[bool] = None


class SocialMedia(BaseModel):
    model_config = ConfigDict(extra="ignore")
    discord: Optional[bool] = None
    facebook: Optional[bool] = None
    instagram: Optional[bool] = None
    reddit: Optional[bool] = None
    twitch: Optional[bool] = None
    twitter: Optional[bool] = None
    youtube: Optional[bool] = None


class Promoted(BaseModel):
    model_config = ConfigDict(extra="ignore")
    contact: Optional[str] = None
    content_type: Optional[ContentType] = None
    fansite_item: Optional[bool] = None
    fansite_item_url: Optional[str] = None
    homepage: Optional[str] = None
    languages: Optional[list[str]] = None
    logo_url: Optional[str] = None
    name: Optional[str] = None
    social_media: Optional[SocialMedia] = None
    specials: Optional[list[str]] = None


class Supported(BaseModel):
    model_config = ConfigDict(extra="ignore")
    contact: Optional[str] = None
    content_type: Optional[ContentType] = None
    fansite_item: Optional[bool] = None
    fansite_item_url: Optional[str] = None
    homepage: Optional[str] = None
    languages: Optional[list[str]] = None
    logo_url: Optional[str] = None
    name: Optional[str] = None
    social_media: Optional[SocialMedia] = None
    specials: Optional[list[str]] = None


class Fansites(BaseModel):
    model_config = ConfigDict(extra="ignore")
    promoted: Optional[list[Promoted]] = None
    supported: Optional[list[Supported]] = None


class FansitesResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")
    fansites: Optional[Fansites] = None
    information: Optional[Information] = None
    

class Guildhall(BaseModel):
    model_config = ConfigDict(extra="ignore")
    name: Optional[str] = None
    paid_until: Optional[str] = None
    world: Optional[str] = None


class Invite(BaseModel):
    model_config = ConfigDict(extra="ignore")
    date: Optional[str] = None
    name: Optional[str] = None


class Member(BaseModel):
    model_config = ConfigDict(extra="ignore")
    joined: Optional[str] = None
    level: Optional[int] = None
    name: Optional[str] = None
    rank: Optional[str] = None
    status: Optional[str] = None
    title: Optional[str] = None
    vocation: Optional[str] = None


class GuildData(BaseModel):
    model_config = ConfigDict(extra="ignore")
    active: Optional[bool] = None
    description: Optional[str] = None
    disband_condition: Optional[str] = None
    disband_date: Optional[str] = None
    founded: Optional[str] = None
    guildhalls: Optional[list[Guildhall]] = None
    homepage: Optional[str] = None
    in_war: Optional[bool] = None
    invites: Optional[list[Invite]] = None
    logo_url: Optional[str] = None
    members: Optional[list[Member]] = None
    members_invited: Optional[int] = None
    members_total: Optional[int] = None
    name: Optional[str] = None
    open_applications: Optional[bool] = None
    players_offline: Optional[int] = None
    players_online: Optional[int] = None
    world: Optional[str] = None


class GuildResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")
    guild: Optional[GuildData] = None
    information: Optional[Information] = None


class Active(BaseModel):
    model_config = ConfigDict(extra="ignore")
    description: Optional[str] = None
    logo_url: Optional[str] = None
    name: Optional[str] = None


class Formation(BaseModel):
    model_config = ConfigDict(extra="ignore")
    description: Optional[str] = None
    logo_url: Optional[str] = None
    name: Optional[str] = None


class Guilds(BaseModel):
    model_config = ConfigDict(extra="ignore")
    active: Optional[list[Active]] = None
    formation: Optional[list[Formation]] = None
    world: Optional[str] = None


class GuildsResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")
    guilds: Optional[Guilds] = None
    information: Optional[Information] = None
    

class Highscore(BaseModel):
    model_config = ConfigDict(extra="ignore")
    level: Optional[int] = None
    name: Optional[str] = None
    rank: Optional[int] = None
    title: Optional[str] = None
    value: Optional[int] = None
    vocation: Optional[str] = None
    world: Optional[str] = None


class HighscorePage(BaseModel):
    model_config = ConfigDict(extra="ignore")
    current_page: Optional[int] = None
    total_pages: Optional[int] = None
    total_records: Optional[int] = None


class Highscores(BaseModel):
    model_config = ConfigDict(extra="ignore")
    category: Optional[str] = None
    highscore_age: Optional[int] = None
    highscore_list: Optional[list[Highscore]] = None
    highscore_page: Optional[HighscorePage] = None
    vocation: Optional[str] = None
    world: Optional[str] = None


class HighscoresResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")
    highscores: Optional[Highscores] = None
    information: Optional[Information] = None
    

class Auction(BaseModel):
    model_config = ConfigDict(extra="ignore")
    auction_end: Optional[str] = None
    auction_ongoing: Optional[bool] = None
    current_bid: Optional[int] = None
    current_bidder: Optional[str] = None


class Rental(BaseModel):
    model_config = ConfigDict(extra="ignore")
    moving_date: Optional[str] = None
    owner: Optional[str] = None
    owner_sex: Optional[str] = None
    paid_until: Optional[str] = None
    transfer_accept: Optional[bool] = None
    transfer_price: Optional[int] = None
    transfer_receiver: Optional[str] = None


class HouseStatus(BaseModel):
    model_config = ConfigDict(extra="ignore")
    auction: Optional[Auction] = None
    is_auctioned: Optional[bool] = None
    is_moving: Optional[bool] = None
    is_rented: Optional[bool] = None
    is_transfering: Optional[bool] = None
    original: Optional[str] = None
    rental: Optional[Rental] = None


class House(BaseModel):
    model_config = ConfigDict(extra="ignore")
    beds: Optional[int] = None
    houseid: Optional[int] = None
    img: Optional[str] = None
    name: Optional[str] = None
    rent: Optional[int] = None
    size: Optional[int] = None
    status: Optional[HouseStatus] = None
    town: Optional[str] = None
    type: Optional[str] = None
    world: Optional[str] = None


class HouseResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")
    house: Optional[House] = None
    information: Optional[Information] = None
    
    
class HousesAuction(BaseModel):
    model_config = ConfigDict(extra="ignore")
    current_bid: Optional[int] = None
    finished: Optional[bool] = None
    time_left: Optional[str] = None


class HouseListItem(BaseModel):
    model_config = ConfigDict(extra="ignore")
    auction: Optional[HousesAuction] = None
    auctioned: Optional[bool] = None
    house_id: Optional[int] = None
    name: Optional[str] = None
    rent: Optional[int] = None
    rented: Optional[bool] = None
    size: Optional[int] = None
    
    
class GuildhallListItem(BaseModel):
    model_config = ConfigDict(extra="ignore")
    auction: Optional[HousesAuction] = None
    auctioned: Optional[bool] = None
    house_id: Optional[int] = None
    name: Optional[str] = None
    rent: Optional[int] = None
    rented: Optional[bool] = None
    size: Optional[int] = None


class HousesData(BaseModel):
    model_config = ConfigDict(extra="ignore")
    guildhall_list: Optional[list[GuildhallListItem]] = None
    house_list: Optional[list[HouseListItem]] = None
    town: Optional[str] = None
    world: Optional[str] = None


class HousesResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")
    houses: Optional[HousesData] = None
    information: Optional[Information] = None
    
    
class Entry(BaseModel):
    model_config = ConfigDict(extra="ignore")
    last_day_killed: Optional[int] = None
    last_day_players_killed: Optional[int] = None
    last_week_killed: Optional[int] = None
    last_week_players_killed: Optional[int] = None
    race: Optional[str] = None


class Total(BaseModel):
    model_config = ConfigDict(extra="ignore")
    last_day_killed: Optional[int] = None
    last_day_players_killed: Optional[int] = None
    last_week_killed: Optional[int] = None
    last_week_players_killed: Optional[int] = None


class Killstatistics(BaseModel):
    model_config = ConfigDict(extra="ignore")
    entries: Optional[list[Entry]] = None
    total: Optional[Total] = None
    world: Optional[str] = None


class KillstatisticsResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")
    killstatistics: Optional[Killstatistics] = None
    information: Optional[Information] = None
    

class NewsItem(BaseModel):
    model_config = ConfigDict(extra="ignore")
    category: Optional[str] = None
    date: Optional[str] = None
    id: Optional[int] = None
    news: Optional[str] = None
    type: Optional[str] = None
    url: Optional[str] = None
    url_api: Optional[str] = None


class NewsListResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")
    news: Optional[list[NewsItem]] = None
    information: Optional[Information] = None


class News(BaseModel):
    model_config = ConfigDict(extra="ignore")
    category: Optional[str] = None
    content: Optional[str] = None
    content_html: Optional[str] = None
    date: Optional[str] = None
    id: Optional[int] = None
    title: Optional[str] = None
    type: Optional[str] = None
    url: Optional[str] = None


class NewsResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")
    news: Optional[News] = None
    information: Optional[Information] = None
    
    
class SpellListItem(BaseModel):
    model_config = ConfigDict(extra="ignore")
    formula: Optional[str] = None
    group_attack: Optional[bool] = None
    group_healing: Optional[bool] = None
    group_support: Optional[bool] = None
    level: Optional[int] = None
    mana: Optional[int] = None
    name: Optional[str] = None
    premium_only: Optional[bool] = None
    price: Optional[int] = None
    spell_id: Optional[str] = None
    type_instant: Optional[bool] = None
    type_rune: Optional[bool] = None


class Spells(BaseModel):
    model_config = ConfigDict(extra="ignore")
    spell_list: Optional[list[SpellListItem]] = None
    spells_filter: Optional[str] = None


class SpellsResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")
    spells: Optional[Spells] = None
    information: Optional[Information] = None


class RuneInformation(BaseModel):
    model_config = ConfigDict(extra="ignore")
    damage_type: Optional[str] = None
    group_attack: Optional[bool] = None
    group_healing: Optional[bool] = None
    group_support: Optional[bool] = None
    level: Optional[int] = None
    magic_level: Optional[int] = None
    vocation: Optional[list[str]] = None


class SpellInformation(BaseModel):
    model_config = ConfigDict(extra="ignore")
    amount: Optional[int] = None
    city: Optional[list[str]] = None
    cooldown_alone: Optional[int] = None
    cooldown_group: Optional[int] = None
    damage_type: Optional[str] = None
    formula: Optional[str] = None
    group_attack: Optional[bool] = None
    group_healing: Optional[bool] = None
    group_support: Optional[bool] = None
    level: Optional[int] = None
    mana: Optional[int] = None
    premium_only: Optional[bool] = None
    price: Optional[int] = None
    soul_points: Optional[int] = None
    type_instant: Optional[bool] = None
    type_rune: Optional[bool] = None
    vocation: Optional[list[str]] = None


class Spell(BaseModel):
    model_config = ConfigDict(extra="ignore")
    description: Optional[str] = None
    has_rune_information: Optional[bool] = None
    has_spell_information: Optional[bool] = None
    image_url: Optional[str] = None
    name: Optional[str] = None
    rune_information: Optional[RuneInformation] = None
    spell_id: Optional[str] = None
    spell_information: Optional[SpellInformation] = None


class SpellResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")
    spell: Optional[Spell] = None
    information: Optional[Information] = None


class OnlinePlayer(BaseModel):
    model_config = ConfigDict(extra="ignore")
    level: Optional[int] = None
    name: Optional[str] = None
    vocation: Optional[str] = None


class World(BaseModel):
    model_config = ConfigDict(extra="ignore")
    battleye_date: Optional[str] = None
    battleye_protected: Optional[bool] = None
    creation_date: Optional[str] = None
    game_world_type: Optional[str] = None
    location: Optional[str] = None
    name: Optional[str] = None
    online_players: Optional[list[OnlinePlayer]] = None
    players_online: Optional[int] = None
    premium_only: Optional[bool] = None
    pvp_type: Optional[str] = None
    record_date: Optional[str] = None
    record_players: Optional[int] = None
    status: Optional[str] = None
    tournament_world_type: Optional[str] = None
    transfer_type: Optional[str] = None
    world_quest_titles: Optional[list[str]] = None


class WorldResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")
    world: Optional[World] = None
    information: Optional[Information] = None
    

class RegularWorld(BaseModel):
    model_config = ConfigDict(extra="ignore")
    battleye_date: Optional[str] = None
    battleye_protected: Optional[bool] = None
    game_world_type: Optional[str] = None
    location: Optional[str] = None
    name: Optional[str] = None
    players_online: Optional[int] = None
    premium_only: Optional[bool] = None
    pvp_type: Optional[str] = None
    status: Optional[str] = None
    tournament_world_type: Optional[str] = None
    transfer_type: Optional[str] = None
    

class TournamentWorld(BaseModel):
    model_config = ConfigDict(extra="ignore")
    battleye_date: Optional[str] = None
    battleye_protected: Optional[bool] = None
    game_world_type: Optional[str] = None
    location: Optional[str] = None
    name: Optional[str] = None
    players_online: Optional[int] = None
    premium_only: Optional[bool] = None
    pvp_type: Optional[str] = None
    status: Optional[str] = None
    tournament_world_type: Optional[str] = None
    transfer_type: Optional[str] = None


class Worlds(BaseModel):
    model_config = ConfigDict(extra="ignore")
    players_online: Optional[int] = None
    record_date: Optional[str] = None
    record_players: Optional[int] = None
    regular_worlds: Optional[list[RegularWorld]] = None
    tournament_worlds: Optional[list[TournamentWorld]] = None


class WorldsResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")
    worlds: Optional[Worlds] = None
    information: Optional[Information] = None
