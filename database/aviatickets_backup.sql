--
-- PostgreSQL database dump
--

\restrict tW2rdAa7XpBEF7Y7GYVHt4BPVmsAoUN34HLJU0lGif3qP2U1BXrCM6zQIQopyE4

-- Dumped from database version 18.3
-- Dumped by pg_dump version 18.3

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: bookings; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.bookings (
    id integer NOT NULL,
    user_id integer NOT NULL,
    flight_id integer NOT NULL,
    passenger_full_name character varying NOT NULL,
    passenger_iin character varying,
    document_type character varying,
    document_number character varying,
    payment_method character varying,
    total_price double precision NOT NULL,
    status character varying,
    order_number character varying NOT NULL,
    created_at timestamp without time zone
);


ALTER TABLE public.bookings OWNER TO postgres;

--
-- Name: bookings_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.bookings_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.bookings_id_seq OWNER TO postgres;

--
-- Name: bookings_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.bookings_id_seq OWNED BY public.bookings.id;


--
-- Name: flights; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.flights (
    id integer NOT NULL,
    airline character varying NOT NULL,
    flight_number character varying NOT NULL,
    origin character varying NOT NULL,
    destination character varying NOT NULL,
    departure_date character varying NOT NULL,
    departure_time character varying NOT NULL,
    arrival_time character varying NOT NULL,
    duration character varying NOT NULL,
    stops integer,
    baggage character varying,
    price double precision NOT NULL,
    seats_left integer,
    load_percent integer,
    created_at timestamp without time zone,
    hand_luggage character varying,
    baggage_included boolean DEFAULT false,
    fare_name character varying,
    included_services character varying,
    meal character varying,
    is_discount boolean DEFAULT false,
    old_price double precision,
    cabin_class character varying,
    refundable boolean DEFAULT false,
    exchangeable boolean DEFAULT false,
    animals_allowed boolean DEFAULT false,
    seat_selection boolean DEFAULT false,
    wifi boolean DEFAULT false,
    entertainment boolean DEFAULT false
);


ALTER TABLE public.flights OWNER TO postgres;

--
-- Name: flights_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.flights_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.flights_id_seq OWNER TO postgres;

--
-- Name: flights_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.flights_id_seq OWNED BY public.flights.id;


--
-- Name: users; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.users (
    id integer NOT NULL,
    full_name character varying NOT NULL,
    email character varying NOT NULL,
    password_hash character varying NOT NULL,
    is_active boolean,
    iin character varying,
    document_type character varying,
    id_card_number character varying,
    id_card_issued_by character varying,
    id_card_expiry_date character varying,
    passport_number character varying,
    passport_expiry_date character varying,
    last_name_en character varying,
    first_name_en character varying,
    default_payment_method character varying,
    created_at timestamp without time zone
);


ALTER TABLE public.users OWNER TO postgres;

--
-- Name: users_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.users_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.users_id_seq OWNER TO postgres;

--
-- Name: users_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.users_id_seq OWNED BY public.users.id;


--
-- Name: bookings id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.bookings ALTER COLUMN id SET DEFAULT nextval('public.bookings_id_seq'::regclass);


--
-- Name: flights id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.flights ALTER COLUMN id SET DEFAULT nextval('public.flights_id_seq'::regclass);


--
-- Name: users id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.users ALTER COLUMN id SET DEFAULT nextval('public.users_id_seq'::regclass);


--
-- Data for Name: bookings; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.bookings (id, user_id, flight_id, passenger_full_name, passenger_iin, document_type, document_number, payment_method, total_price, status, order_number, created_at) FROM stdin;
1	1	9	Данил Косилов Алексеевич	\N	\N	\N	Kaspi	133800	Отменён	FG-20260421100113-1	2026-04-21 10:01:13.406856
2	1	33	Данил Косилов Алексеевич	\N	\N	\N	Halyk Bank	127000	Отменён	FG-20260421102532-1	2026-04-21 10:25:32.708311
3	2	41	Зупаров Далер Куанышбекович	\N	\N	\N	Kaspi	173900	Отменён	FG-20260421163459-2	2026-04-21 16:34:59.963405
4	2	41	Зупаров Далер Куанышбекович	\N	\N	\N	Kaspi	173900	Отменён	FG-20260421170440-2	2026-04-21 17:04:40.005042
5	2	41	Зупаров Далер Куанышбекович	\N	\N	\N	Kaspi	173900	Отменён	FG-20260421171904-2	2026-04-21 17:19:04.016252
6	2	40	Зупаров Далер Куанышбекович	\N	\N	\N	Kaspi	198000	Отменён	FG-20260421171950-2	2026-04-21 17:19:50.186338
7	2	41	Зупаров Далер Куанышбекович	\N	\N	\N	Kaspi	173900	Отменён	FG-20260421173905-2	2026-04-21 17:39:05.445366
8	2	40	Зупаров Далер Куанышбекович	\N	\N	\N	Kaspi	198000	Отменён	FG-20260421173916-2	2026-04-21 17:39:16.315015
9	2	40	Зупаров Далер Куанышбекович	\N	\N	\N	Kaspi	198000	Отменён	FG-20260421173931-2	2026-04-21 17:39:31.685037
10	2	8	Зупаров Далер Куанышбекович	\N	\N	\N	Visa / Mastercard	63800	Оформлен	FG-20260421174917-2	2026-04-21 17:49:17.912407
11	3	11	Курамбаев Султан Жангельдин	\N	\N	\N	Kaspi	32500	Оформлен	FG-20260421175657-3	2026-04-21 17:56:57.057271
12	3	39	Курамбаев Султан Жангельдин	\N	\N	\N	Halyk Bank	70200	Отменён	FG-20260421175806-3	2026-04-21 17:58:06.369974
13	4	42	Керимбеков Нурлан Сабурулы	\N	\N	\N	Kaspi	246000	Оформлен	FG-20260425162015-4	2026-04-25 16:20:15.342576
14	2	41	Зупаров Далер Куанышбекович	\N	\N	\N	Kaspi	173900	Отменён	FG-20260429072736-2	2026-04-29 07:27:36.374813
\.


--
-- Data for Name: flights; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.flights (id, airline, flight_number, origin, destination, departure_date, departure_time, arrival_time, duration, stops, baggage, price, seats_left, load_percent, created_at, hand_luggage, baggage_included, fare_name, included_services, meal, is_discount, old_price, cabin_class, refundable, exchangeable, animals_allowed, seat_selection, wifi, entertainment) FROM stdin;
2	SCAT	DV 701	Алматы	Шымкент	2026-05-11	12:10	13:35	1 ч 25 мин	0	20 кг	22100	11	61	\N	\N	f	\N	\N	\N	f	\N	Economy	f	f	f	f	f	f
3	FlyArystan	FS 7057	Алматы	Астана	2026-05-12	19:15	21:00	1 ч 45 мин	0	10 кг	19800	12	58	\N	\N	f	\N	\N	\N	f	\N	Economy	f	f	f	f	f	f
36	S7 Airlines	S7 3264	Алматы	Новосибирск	2026-05-20	09:15	11:05	2 ч 50 мин	0	23 кг	54100	10	64	\N	Ручная кладь 10 кг	t	Economy Basic	Перелёт, багаж, ручная кладь	Нет	f	\N	Economy	f	f	f	f	f	f
8	Победа	DP 422	Астана	Москва	2026-05-17	06:25	08:40	4 ч 15 мин	0	10 кг	63800	13	52	\N	\N	f	\N	\N	\N	f	\N	Economy	f	f	f	f	f	f
9	VietJet	VJ 145	Алматы	Дананг	2026-05-18	00:55	09:35	8 ч 40 мин	0	20 кг	133800	9	72	\N	\N	f	\N	\N	\N	f	\N	Economy	f	f	f	f	f	f
16	SCAT	DV 701	Алматы	Астана	2026-05-20	06:50	08:40	1 ч 50 мин	0	20 кг	25900	11	58	\N	Ручная кладь 5 кг	t	Standard	Перелёт, ручная кладь, багаж 20 кг	Нет	f	\N	Economy	f	f	f	f	f	f
17	SCAT	DV 523	Алматы	Шымкент	2026-05-20	15:00	16:20	1 ч 20 мин	0	20 кг	18900	14	47	\N	Ручная кладь 5 кг	t	Standard	Перелёт, багаж 20 кг, ручная кладь	Нет	t	22900	Economy	f	f	f	f	f	f
18	SCAT	DV 487	Алматы	Тбилиси	2026-05-21	22:15	01:30	4 ч 15 мин	0	20 кг	93400	7	76	\N	Ручная кладь 5 кг	t	Comfort	Перелёт, багаж, ручная кладь, выбор места	Снэк	f	\N	Economy	f	f	f	f	f	f
19	SCAT	DV 990	Алматы	Баку	2026-05-23	20:35	23:10	3 ч 35 мин	0	20 кг	79400	9	66	\N	Ручная кладь 5 кг	t	Standard	Перелёт, багаж, ручная кладь	Нет	t	87900	Economy	f	f	f	f	f	f
20	FlyArystan	FS 7057	Алматы	Астана	2026-05-20	19:15	21:00	1 ч 45 мин	0	\N	16900	15	52	\N	Ручная кладь 5 кг	f	Basic	Только перелёт и ручная кладь 5 кг	Нет	t	20900	Economy	f	f	f	f	f	f
21	FlyArystan	FS 7021	Алматы	Шымкент	2026-05-20	13:20	14:45	1 ч 25 мин	0	\N	17900	17	43	\N	Ручная кладь 5 кг	f	Basic	Только перелёт и ручная кладь	Нет	f	\N	Economy	f	f	f	f	f	f
22	FlyArystan	FS 7343	Алматы	Костанай	2026-05-21	11:55	13:50	1 ч 55 мин	0	\N	21400	8	71	\N	Ручная кладь 5 кг	f	Basic	Перелёт, ручная кладь 5 кг	Нет	t	26900	Economy	f	f	f	f	f	f
23	FlyArystan	FS 7555	Алматы	Кутаиси	2026-05-22	21:40	01:20	4 ч 40 мин	0	\N	70300	10	64	\N	Ручная кладь 5 кг	f	Promo	Перелёт, ручная кладь	Нет	t	82100	Economy	f	f	f	f	f	f
34	VietJet	VJ 91	Алматы	Ханой	2026-05-21	23:30	07:40	8 ч 10 мин	0	\N	129900	8	74	\N	Ручная кладь 7 кг	f	Eco	Перелёт, ручная кладь	Нет	f	\N	Economy	f	f	f	f	f	f
35	VietJet	VJ 145	Алматы	Дананг	2026-05-22	00:55	09:35	8 ч 40 мин	0	\N	133800	9	72	\N	Ручная кладь 7 кг	f	Promo	Перелёт, ручная кладь	Нет	t	152800	Economy	f	f	f	f	f	f
38	Победа	DP 518	Алматы	Москва	2026-05-21	20:10	22:35	4 ч 25 мин	0	\N	66100	12	57	\N	Ручная кладь 5 кг	f	Базовый	Перелёт, ручная кладь	Нет	t	74200	Economy	f	f	f	f	f	f
33	VietJet	VJ 52	Алматы	Нячанг	2026-05-20	01:10	09:20	8 ч 10 мин	0	\N	127000	7	77	\N	Ручная кладь 7 кг	f	Eco	Перелёт, ручная кладь	Нет	t	141000	Economy	f	f	f	f	f	f
5	Flydubai	FZ 1302	Алматы	Дубай	2026-05-14	05:25	08:20	4 ч 55 мин	0	20 кг	115500	8	73	\N	\N	f	\N	\N	\N	f	\N	Economy	f	f	f	f	f	f
7	S7 Airlines	S7 3264	Алматы	Новосибирск	2026-05-16	09:15	11:05	2 ч 50 мин	0	23 кг	54100	10	64	\N	\N	f	\N	\N	\N	f	\N	Economy	f	f	f	f	f	f
10	China Airlines	CI 702	Алматы	Тайбэй	2026-05-19	22:10	08:20	9 ч 10 мин	0	25 кг	198000	6	80	\N	\N	f	\N	\N	\N	f	\N	Economy	f	f	f	f	f	f
27	Flydubai	FZ 1302	Алматы	Дубай	2026-05-20	05:25	08:20	4 ч 55 мин	0	20 кг	119500	8	74	\N	Ручная кладь 7 кг	t	Value	Перелёт, ручная кладь, багаж, онлайн-регистрация	Нет	f	\N	Economy	f	f	f	f	f	f
28	Flydubai	FZ 1881	Алматы	Мале	2026-05-21	05:25	13:10	8 ч 45 мин	1	20 кг	176900	5	84	\N	Ручная кладь 7 кг	t	Value	Перелёт, багаж, ручная кладь	Снэк	t	189900	Economy	f	f	f	f	f	f
39	Победа	DP 611	Алматы	Санкт-Петербург	2026-05-22	04:50	08:15	5 ч 25 мин	0	\N	70200	9	66	\N	Ручная кладь 5 кг	f	Базовый	Перелёт, ручная кладь	Нет	f	\N	Economy	f	f	f	f	f	f
29	Flydubai	FZ 1407	Алматы	Тбилиси	2026-05-22	06:10	10:20	5 ч 10 мин	1	\N	88700	9	68	\N	Ручная кладь 7 кг	f	Lite	Перелёт, ручная кладь	Нет	t	96700	Economy	f	f	f	f	f	f
37	S7 Airlines	S7 4510	Алматы	Иркутск	2026-05-21	03:30	06:40	3 ч 10 мин	0	23 кг	58700	6	79	\N	Ручная кладь 10 кг	t	Economy Standard	Перелёт, багаж 23 кг, ручная кладь	Нет	t	64900	Economy	f	f	f	f	f	f
32	Emirates	EK 773	Алматы	Лондон	2026-05-23	03:05	15:40	15 ч 35 мин	1	30 кг	317000	2	97	\N	Ручная кладь 7 кг	t	Economy Flex	Перелёт, багаж, питание, мультимедиа	Горячее питание	f	\N	Business	f	f	f	f	f	f
1	Air Astana	KC 851	Алматы	Астана	2026-05-10	08:30	10:15	1 ч 45 мин	0	20 кг	24500	8	72	\N	\N	f	\N	\N	\N	f	\N	Economy	f	f	f	f	f	f
4	Turkish Airlines	TK 351	Алматы	Стамбул	2026-05-13	04:10	08:15	6 ч 05 мин	0	25 кг	96000	6	84	\N	\N	f	\N	\N	\N	f	\N	Economy	f	f	f	f	f	f
6	Emirates	EK 213	Алматы	Дубай	2026-05-15	03:05	06:05	5 ч 00 мин	0	30 кг	162000	4	92	\N	\N	f	\N	\N	\N	f	\N	Economy	f	f	f	f	f	f
12	Air Astana	KC 621	Алматы	Шымкент	2026-05-20	12:10	13:35	1 ч 25 мин	0	23 кг	24900	10	63	\N	Ручная кладь 8 кг	t	Economy Flex	Перелёт, ручная кладь, багаж, обмен билета	Снэк	t	29500	Economy	f	f	f	f	f	f
13	Air Astana	KC 897	Алматы	Актау	2026-05-21	07:20	10:05	2 ч 45 мин	0	23 кг	41900	6	82	\N	Ручная кладь 8 кг	t	Economy Standard	Перелёт, ручная кладь, багаж 23 кг	Напитки	f	\N	Economy	f	f	f	f	f	f
14	Air Astana	KC 109	Алматы	Стамбул	2026-05-22	05:40	08:55	6 ч 15 мин	0	23 кг	138000	5	86	\N	Ручная кладь 8 кг	t	Economy Saver	Перелёт, багаж, ручная кладь, мультимедиа	Горячее питание	f	\N	Economy	f	f	f	f	f	f
15	Air Astana	KC 120	Алматы	Дели	2026-05-22	01:25	05:10	4 ч 45 мин	0	23 кг	149000	8	69	\N	Ручная кладь 8 кг	t	Economy Standard	Перелёт, багаж 23 кг, ручная кладь	Горячее питание	t	167000	Economy	f	f	f	f	f	f
24	Turkish Airlines	TK 351	Алматы	Стамбул	2026-05-20	04:10	08:15	6 ч 05 мин	0	30 кг	156000	6	88	\N	Ручная кладь 8 кг	t	Economy Promo	Перелёт, ручная кладь, багаж 30 кг, питание, мультимедиа	Горячее питание	f	\N	Economy	f	f	f	f	f	f
25	Turkish Airlines	TK 421	Алматы	Анкара	2026-05-21	02:50	07:20	6 ч 30 мин	1	30 кг	149500	7	73	\N	Ручная кладь 8 кг	t	Economy Standard	Перелёт, багаж, ручная кладь, питание	Горячее питание	t	171000	Economy	f	f	f	f	f	f
26	Turkish Airlines	TK 612	Алматы	Барселона	2026-05-23	04:10	13:20	12 ч 10 мин	1	30 кг	214000	4	91	\N	Ручная кладь 8 кг	t	Economy Saver	Перелёт, багаж, питание, мультимедиа	Горячее питание	f	\N	Economy	f	f	f	f	f	f
30	Emirates	EK 213	Алматы	Дубай	2026-05-20	03:05	06:05	5 ч 00 мин	0	30 кг	178000	4	92	\N	Ручная кладь 7 кг	t	Economy Flex	Перелёт, багаж 30 кг, питание, мультимедиа	Горячее питание	f	\N	Economy	f	f	f	f	f	f
31	Emirates	EK 501	Алматы	Бангкок	2026-05-21	03:05	14:50	12 ч 45 мин	1	30 кг	221000	3	95	\N	Ручная кладь 7 кг	t	Economy Saver	Перелёт, багаж, питание, мультимедиа	Горячее питание	t	244000	Economy	f	f	f	f	f	f
40	China Airlines	CI 702	Алматы	Тайбэй	2026-05-20	22:10	08:20	9 ч 10 мин	0	25 кг	198000	6	80	\N	Ручная кладь 7 кг	t	Economy Saver	Перелёт, багаж, ручная кладь, питание	Горячее питание	f	\N	Economy	f	f	f	f	f	f
11	Air Astana	KC 851	Алматы	Астана	2026-05-20	08:30	10:15	1 ч 45 мин	0	23 кг	32500	6	78	\N	Ручная кладь 8 кг	t	Economy Standard	Перелёт, ручная кладь, багаж 23 кг, выбор места при регистрации	Снэк	f	\N	Economy	f	f	f	f	f	f
42	China Airlines	CI 918	Алматы	Токио	2026-05-23	22:10	11:55	12 ч 45 мин	1	25 кг	246000	3	90	\N	Ручная кладь 7 кг	t	Economy Standard	Перелёт, багаж, питание, мультимедиа	Горячее питание	f	\N	Economy	f	f	f	f	f	f
41	China Airlines	CI 812	Алматы	Сеул	2026-05-21	23:20	08:40	8 ч 20 мин	1	25 кг	173900	7	76	\N	Ручная кладь 7 кг	t	Economy Standard	Перелёт, багаж, питание	Горячее питание	t	189900	Economy	f	f	f	f	f	f
\.


--
-- Data for Name: users; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.users (id, full_name, email, password_hash, is_active, iin, document_type, id_card_number, id_card_issued_by, id_card_expiry_date, passport_number, passport_expiry_date, last_name_en, first_name_en, default_payment_method, created_at) FROM stdin;
1	Данил Косилов Алексеевич	menlucky000@gmail.com	$2b$12$UzSFteWsOrXc0XeD3gufE.BdMXoYJLy7vHr9.QoIURu6a1Dlu5iF.	t	\N	\N	\N	\N	\N	\N	\N	\N	\N	Kaspi	2026-04-21 09:58:33.053733
2	Зупаров Далер Куанышбекович	daler0804@gmail.com	$2b$12$2UpDBqnvVSiI3JT3YU6dje52Few2AtWLuPlt7/hQI33lt4puB0Y3W	t	\N	\N	\N	\N	\N	\N	\N	\N	\N	Kaspi	2026-04-21 15:23:08.600178
3	Курамбаев Султан Жангельдин	zhangeldin@gmail.com	$2b$12$mZkCPwqNWlBXF50ATzIfauBq2zttHOBQyWAIHl3a.2bMowrCxow52	t	\N	\N	\N	\N	\N	\N	\N	\N	\N	Kaspi	2026-04-21 17:50:07.416355
4	Керимбеков Нурлан Сабурулы	saburov@gmail.com	$2b$12$lzmenaubwa8NTLq3wVnicOhJnmiF4RF.aQv3y58pCe862bujmiALC	t	\N	\N	\N	\N	\N	\N	\N	\N	\N	Kaspi	2026-04-25 16:18:52.360987
\.


--
-- Name: bookings_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.bookings_id_seq', 14, true);


--
-- Name: flights_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.flights_id_seq', 42, true);


--
-- Name: users_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.users_id_seq', 4, true);


--
-- Name: bookings bookings_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.bookings
    ADD CONSTRAINT bookings_pkey PRIMARY KEY (id);


--
-- Name: flights flights_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.flights
    ADD CONSTRAINT flights_pkey PRIMARY KEY (id);


--
-- Name: users users_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.users
    ADD CONSTRAINT users_pkey PRIMARY KEY (id);


--
-- Name: ix_bookings_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_bookings_id ON public.bookings USING btree (id);


--
-- Name: ix_bookings_order_number; Type: INDEX; Schema: public; Owner: postgres
--

CREATE UNIQUE INDEX ix_bookings_order_number ON public.bookings USING btree (order_number);


--
-- Name: ix_flights_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_flights_id ON public.flights USING btree (id);


--
-- Name: ix_users_email; Type: INDEX; Schema: public; Owner: postgres
--

CREATE UNIQUE INDEX ix_users_email ON public.users USING btree (email);


--
-- Name: ix_users_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_users_id ON public.users USING btree (id);


--
-- Name: bookings bookings_flight_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.bookings
    ADD CONSTRAINT bookings_flight_id_fkey FOREIGN KEY (flight_id) REFERENCES public.flights(id);


--
-- Name: bookings bookings_user_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.bookings
    ADD CONSTRAINT bookings_user_id_fkey FOREIGN KEY (user_id) REFERENCES public.users(id);


--
-- PostgreSQL database dump complete
--

\unrestrict tW2rdAa7XpBEF7Y7GYVHt4BPVmsAoUN34HLJU0lGif3qP2U1BXrCM6zQIQopyE4

