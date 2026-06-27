from datetime import timedelta

from feast import Entity, FeatureView, Field, FileSource
from feast.types import Float32

team = Entity(
    name="team",
    join_keys=["team_name"],
    description="Time de futebol",
)

team_stats_source = FileSource(
    path="/features/team_match_features.parquet",
    timestamp_field="event_timestamp",
)

team_stats_fv = FeatureView(
    name="team_match_stats",
    entities=[team],
    ttl=timedelta(days=365),
    schema=[
        Field(name="overall_pts_last5", dtype=Float32, description="Pontos médios nos últimos 5 jogos"),
        Field(name="home_pts_last5",    dtype=Float32, description="Pontos médios nos últimos 5 jogos em casa"),
        Field(name="away_pts_last5",    dtype=Float32, description="Pontos médios nos últimos 5 jogos fora"),
        Field(name="avg_gf_last5",      dtype=Float32, description="Média de gols marcados nos últimos 5 jogos"),
        Field(name="avg_ga_last5",      dtype=Float32, description="Média de gols sofridos nos últimos 5 jogos"),
    ],
    source=team_stats_source,
)
