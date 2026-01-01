drop table if exists folders;

create table folders (
    id integer primary key autoincrement,
    folder varchar(256) not null
);

drop table if exists files;

create table files (
    id integer primary key autoincrement,
    folder integer not null references folders (id),
    filename varchar(128) not null
);
