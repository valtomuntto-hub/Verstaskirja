create table asiakkaat (
    asiakas_id integer primary key,
    nimi text not null,
    sahkoposti text,
    puhelin text
);

create table tyot (
    tyo_id  integer primary key,
    asiakas_id integer not null references asiakkaat(asiakas_id),
    kuvaus text not null,
    hinta real,
    aikataulu text,
    muistiinpanot text,
    tila text not null default "arvio"
check (tila in ('arvio', 'jonossa', 'työn alla', 'valmis', 'noudettu'))
);

create table kuvat (
    kuva_id integer primary key,
    tyo_id integer not null references tyot(tyo_id),
    tiedostonimi text not null,
    tyyppi  text not null check (tyyppi in ('ennen', 'jälkeen'))
);