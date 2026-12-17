CREATE TABLE public.sinas (
    location TEXT NOT NULL,
    location_id BIGINT NOT NULL,
    taxon TEXT NOT NULL,
    taxon_id BIGINT NOT NULL,
    event_date TEXT NOT NULL,
    habitat TEXT NOT NULL,
    occurrence_status TEXT NOT NULL,
    establishment_means TEXT NOT NULL,
    degree_of_establishment TEXT NOT NULL,
    pathway TEXT NOT NULL,
    dataset_name TEXT NOT NULL,
    bibliographic_citation TEXT NOT NULL
);