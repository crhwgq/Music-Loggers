CREATE TABLE Artist_Band (
    artist_name varchar(40) PRIMARY KEY,
    biography varchar(200)
);

CREATE TABLE Users (
    username varchar(16) PRIMARY KEY,
    user_password varchar(20),
    user_type INTEGER,
    about_me varchar(200),
    CHECK (user_type == 1 OR user_type == 2 OR user_type == 3)
);

CREATE TABLE Favorite_Artists (
    username varchar(16) references Users,
    artist_name varchar(40) references Artist_Band
);

CREATE TABLE Releases (
    release_id INTEGER PRIMARY KEY,
    release_name varchar(50),
    main_artist varchar(40) references Artist_Band(artist_name),
    release_year int,
    label varchar(30),
    release_type varchar(20),
    avg_rating FLOAT,
    CHECK (release_year <= 2024 AND release_year >= 0),
    CHECK (avg_rating >= 0 AND avg_rating <= 5)
);

CREATE TABLE Song (
    track_num INTEGER,
    song_name varchar(100),
    runtime INTEGER,
    release_id INTEGER references Releases,
    featured_artist varchar(40) references Artist_Band(artist_name),
    avg_rating FLOAT,
    PRIMARY KEY(release_id, song_name),
    CHECK (avg_rating >= 0 AND avg_rating <= 5)
);

CREATE TABLE Review (
    review_id INTEGER,
    username varchar(16) references Users,
    song_name varchar(100) references Song,
    release_id INTEGER references Releases,
    review_description varchar(200),
    rating INTEGER,
    review_date INTEGER,
    review_time INTEGER,
    PRIMARY KEY(review_id, username)
);