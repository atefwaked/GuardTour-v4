--
-- PostgreSQL database dump
--

\restrict 1K2yuElWA9h2ZAlgb4WGesZ8AVeVf3YBAnd9i1hS4O4yFzrmDZJvQunV93buq0J

-- Dumped from database version 16.14 (Debian 16.14-1.pgdg13+1)
-- Dumped by pg_dump version 16.14 (Debian 16.14-1.pgdg13+1)

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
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
-- Name: alembic_version; Type: TABLE; Schema: public; Owner: guardadmin
--

CREATE TABLE public.alembic_version (
    version_num character varying(32) NOT NULL
);


ALTER TABLE public.alembic_version OWNER TO guardadmin;

--
-- Name: checkpoints; Type: TABLE; Schema: public; Owner: guardadmin
--

CREATE TABLE public.checkpoints (
    id integer NOT NULL,
    checkpoint_code character varying(30) NOT NULL,
    checkpoint_name character varying(150) NOT NULL,
    company_id integer,
    location character varying(255),
    qr_code character varying(255),
    nfc_uid character varying(100),
    rfid_uid character varying(100),
    notes character varying(500),
    is_active boolean NOT NULL,
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL,
    latitude double precision,
    longitude double precision
);


ALTER TABLE public.checkpoints OWNER TO guardadmin;

--
-- Name: checkpoints_id_seq; Type: SEQUENCE; Schema: public; Owner: guardadmin
--

CREATE SEQUENCE public.checkpoints_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.checkpoints_id_seq OWNER TO guardadmin;

--
-- Name: checkpoints_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: guardadmin
--

ALTER SEQUENCE public.checkpoints_id_seq OWNED BY public.checkpoints.id;


--
-- Name: companies; Type: TABLE; Schema: public; Owner: guardadmin
--

CREATE TABLE public.companies (
    id integer NOT NULL,
    company_code character varying(30) NOT NULL,
    company_name character varying(150) NOT NULL,
    address character varying(255),
    contact_person character varying(100),
    mobile character varying(30),
    email character varying(150),
    logo character varying(255),
    is_active boolean NOT NULL,
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL
);


ALTER TABLE public.companies OWNER TO guardadmin;

--
-- Name: companies_id_seq; Type: SEQUENCE; Schema: public; Owner: guardadmin
--

CREATE SEQUENCE public.companies_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.companies_id_seq OWNER TO guardadmin;

--
-- Name: companies_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: guardadmin
--

ALTER SEQUENCE public.companies_id_seq OWNED BY public.companies.id;


--
-- Name: devices; Type: TABLE; Schema: public; Owner: guardadmin
--

CREATE TABLE public.devices (
    id integer NOT NULL,
    device_code character varying(30) NOT NULL,
    imei character varying(50) NOT NULL,
    android_id character varying(100) NOT NULL,
    model character varying(100) NOT NULL,
    guard_id integer,
    battery integer NOT NULL,
    is_online boolean NOT NULL,
    latitude double precision,
    longitude double precision,
    last_seen timestamp without time zone,
    last_ip character varying(100),
    android_version character varying(30),
    app_version character varying(30)
);


ALTER TABLE public.devices OWNER TO guardadmin;

--
-- Name: devices_id_seq; Type: SEQUENCE; Schema: public; Owner: guardadmin
--

CREATE SEQUENCE public.devices_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.devices_id_seq OWNER TO guardadmin;

--
-- Name: devices_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: guardadmin
--

ALTER SEQUENCE public.devices_id_seq OWNED BY public.devices.id;


--
-- Name: guards; Type: TABLE; Schema: public; Owner: guardadmin
--

CREATE TABLE public.guards (
    id integer NOT NULL,
    guard_code character varying(30) NOT NULL,
    full_name character varying(150) NOT NULL,
    national_id character varying(20),
    mobile character varying(30),
    email character varying(150),
    company character varying(100),
    branch character varying(100),
    department character varying(100),
    shift character varying(50),
    job_title character varying(100),
    hire_date date,
    photo character varying(255),
    qr_code character varying(255),
    nfc_uid character varying(100),
    rfid_uid character varying(100),
    is_active boolean NOT NULL,
    notes character varying(500),
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL
);


ALTER TABLE public.guards OWNER TO guardadmin;

--
-- Name: guards_id_seq; Type: SEQUENCE; Schema: public; Owner: guardadmin
--

CREATE SEQUENCE public.guards_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.guards_id_seq OWNER TO guardadmin;

--
-- Name: guards_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: guardadmin
--

ALTER SEQUENCE public.guards_id_seq OWNED BY public.guards.id;


--
-- Name: patrol_logs; Type: TABLE; Schema: public; Owner: guardadmin
--

CREATE TABLE public.patrol_logs (
    id integer NOT NULL,
    patrol_run_id integer NOT NULL,
    checkpoint_id integer NOT NULL,
    scan_time timestamp without time zone,
    sequence_no integer NOT NULL
);


ALTER TABLE public.patrol_logs OWNER TO guardadmin;

--
-- Name: patrol_logs_id_seq; Type: SEQUENCE; Schema: public; Owner: guardadmin
--

CREATE SEQUENCE public.patrol_logs_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.patrol_logs_id_seq OWNER TO guardadmin;

--
-- Name: patrol_logs_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: guardadmin
--

ALTER SEQUENCE public.patrol_logs_id_seq OWNED BY public.patrol_logs.id;


--
-- Name: patrol_runs; Type: TABLE; Schema: public; Owner: guardadmin
--

CREATE TABLE public.patrol_runs (
    id integer NOT NULL,
    patrol_template_id integer NOT NULL,
    guard_id integer NOT NULL,
    status character varying(20) NOT NULL,
    started_at timestamp without time zone,
    completed_at timestamp without time zone,
    created_at timestamp without time zone NOT NULL
);


ALTER TABLE public.patrol_runs OWNER TO guardadmin;

--
-- Name: patrol_runs_id_seq; Type: SEQUENCE; Schema: public; Owner: guardadmin
--

CREATE SEQUENCE public.patrol_runs_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.patrol_runs_id_seq OWNER TO guardadmin;

--
-- Name: patrol_runs_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: guardadmin
--

ALTER SEQUENCE public.patrol_runs_id_seq OWNED BY public.patrol_runs.id;


--
-- Name: patrol_template_details; Type: TABLE; Schema: public; Owner: guardadmin
--

CREATE TABLE public.patrol_template_details (
    id integer NOT NULL,
    patrol_template_id integer NOT NULL,
    checkpoint_id integer NOT NULL,
    sequence_no integer NOT NULL,
    expected_minutes integer NOT NULL
);


ALTER TABLE public.patrol_template_details OWNER TO guardadmin;

--
-- Name: patrol_template_details_id_seq; Type: SEQUENCE; Schema: public; Owner: guardadmin
--

CREATE SEQUENCE public.patrol_template_details_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.patrol_template_details_id_seq OWNER TO guardadmin;

--
-- Name: patrol_template_details_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: guardadmin
--

ALTER SEQUENCE public.patrol_template_details_id_seq OWNED BY public.patrol_template_details.id;


--
-- Name: patrol_templates; Type: TABLE; Schema: public; Owner: guardadmin
--

CREATE TABLE public.patrol_templates (
    id integer NOT NULL,
    patrol_code character varying(30) NOT NULL,
    patrol_name character varying(150) NOT NULL,
    company_id integer,
    description character varying(500),
    expected_minutes integer NOT NULL,
    is_active boolean NOT NULL,
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL
);


ALTER TABLE public.patrol_templates OWNER TO guardadmin;

--
-- Name: patrol_templates_id_seq; Type: SEQUENCE; Schema: public; Owner: guardadmin
--

CREATE SEQUENCE public.patrol_templates_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.patrol_templates_id_seq OWNER TO guardadmin;

--
-- Name: patrol_templates_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: guardadmin
--

ALTER SEQUENCE public.patrol_templates_id_seq OWNED BY public.patrol_templates.id;


--
-- Name: checkpoints id; Type: DEFAULT; Schema: public; Owner: guardadmin
--

ALTER TABLE ONLY public.checkpoints ALTER COLUMN id SET DEFAULT nextval('public.checkpoints_id_seq'::regclass);


--
-- Name: companies id; Type: DEFAULT; Schema: public; Owner: guardadmin
--

ALTER TABLE ONLY public.companies ALTER COLUMN id SET DEFAULT nextval('public.companies_id_seq'::regclass);


--
-- Name: devices id; Type: DEFAULT; Schema: public; Owner: guardadmin
--

ALTER TABLE ONLY public.devices ALTER COLUMN id SET DEFAULT nextval('public.devices_id_seq'::regclass);


--
-- Name: guards id; Type: DEFAULT; Schema: public; Owner: guardadmin
--

ALTER TABLE ONLY public.guards ALTER COLUMN id SET DEFAULT nextval('public.guards_id_seq'::regclass);


--
-- Name: patrol_logs id; Type: DEFAULT; Schema: public; Owner: guardadmin
--

ALTER TABLE ONLY public.patrol_logs ALTER COLUMN id SET DEFAULT nextval('public.patrol_logs_id_seq'::regclass);


--
-- Name: patrol_runs id; Type: DEFAULT; Schema: public; Owner: guardadmin
--

ALTER TABLE ONLY public.patrol_runs ALTER COLUMN id SET DEFAULT nextval('public.patrol_runs_id_seq'::regclass);


--
-- Name: patrol_template_details id; Type: DEFAULT; Schema: public; Owner: guardadmin
--

ALTER TABLE ONLY public.patrol_template_details ALTER COLUMN id SET DEFAULT nextval('public.patrol_template_details_id_seq'::regclass);


--
-- Name: patrol_templates id; Type: DEFAULT; Schema: public; Owner: guardadmin
--

ALTER TABLE ONLY public.patrol_templates ALTER COLUMN id SET DEFAULT nextval('public.patrol_templates_id_seq'::regclass);


--
-- Data for Name: alembic_version; Type: TABLE DATA; Schema: public; Owner: guardadmin
--

COPY public.alembic_version (version_num) FROM stdin;
21080ff4ec37
\.


--
-- Data for Name: checkpoints; Type: TABLE DATA; Schema: public; Owner: guardadmin
--

COPY public.checkpoints (id, checkpoint_code, checkpoint_name, company_id, location, qr_code, nfc_uid, rfid_uid, notes, is_active, created_at, updated_at, latitude, longitude) FROM stdin;
2	CP002	Main Sterait	\N	Factory	checkpoint_2.png				t	2026-07-08 08:34:03.059817	2026-07-08 08:34:03.098596	30.12555	31.2365
3	CP003	Warehouse	\N	Store	checkpoint_3.png				t	2026-07-08 13:35:37.652847	2026-07-08 13:35:37.694858	30.1282	31.2389
1	CP000	Main Gate	\N	Factory					t	2026-07-08 06:38:37.784997	2026-07-13 10:02:39.821967	30.12345	31.23456
\.


--
-- Data for Name: companies; Type: TABLE DATA; Schema: public; Owner: guardadmin
--

COPY public.companies (id, company_code, company_name, address, contact_person, mobile, email, logo, is_active, created_at, updated_at) FROM stdin;
1	C001	ABC Security	Cairo		01012345678			t	2026-07-07 21:14:55.434821	2026-07-07 21:14:55.43484
2	C002	ABC Security	Cairo		01012345678			t	2026-07-10 19:29:00.88927	2026-07-10 19:29:00.88928
\.


--
-- Data for Name: devices; Type: TABLE DATA; Schema: public; Owner: guardadmin
--

COPY public.devices (id, device_code, imei, android_id, model, guard_id, battery, is_online, latitude, longitude, last_seen, last_ip, android_version, app_version) FROM stdin;
1	D001	123456789012345	ANDROID001	Samsung A15	4	91	t	30.126	31.245	2026-07-12 07:53:47.883938	\N	\N	\N
\.


--
-- Data for Name: guards; Type: TABLE DATA; Schema: public; Owner: guardadmin
--

COPY public.guards (id, guard_code, full_name, national_id, mobile, email, company, branch, department, shift, job_title, hire_date, photo, qr_code, nfc_uid, rfid_uid, is_active, notes, created_at, updated_at) FROM stdin;
1	G001	Guard Test1		01000157286		ksa					\N	392a84ae-cc8f-43c7-82b3-5965db37f11a.JPG				t		2026-07-06 14:04:59.934576	2026-07-07 20:12:54.574587
4	G003	test3				ksa					\N					t		2026-07-11 19:17:09.342716	2026-07-11 19:17:09.342724
3	G002	Guard Test2				ksa					\N	b5123904-7cdc-4dcc-be9d-c545e8d24598.JPG				t		2026-07-07 18:47:28.016133	2026-07-12 20:21:47.796528
\.


--
-- Data for Name: patrol_logs; Type: TABLE DATA; Schema: public; Owner: guardadmin
--

COPY public.patrol_logs (id, patrol_run_id, checkpoint_id, scan_time, sequence_no) FROM stdin;
1	1	2	2026-07-10 21:04:13.16515	1
2	1	1	2026-07-10 21:04:25.515385	2
3	1	3	2026-07-10 21:04:34.021247	3
7	4	3	\N	1
8	4	2	\N	2
9	4	1	\N	3
11	5	1	\N	2
12	5	3	\N	3
13	7	3	\N	1
14	7	2	\N	2
15	7	1	\N	3
4	2	2	2026-07-12 18:51:16.579078	1
5	2	1	2026-07-12 18:51:22.410061	2
6	2	3	2026-07-12 18:51:28.955023	3
10	5	2	2026-07-13 10:01:33.411131	1
16	8	1	\N	1
17	8	2	\N	2
18	8	3	\N	3
19	10	3	\N	1
20	10	2	\N	2
21	10	1	\N	3
22	11	1	\N	1
23	11	2	\N	2
24	11	3	\N	3
25	12	1	\N	1
26	12	2	\N	2
27	12	3	\N	3
28	13	1	\N	1
29	13	2	\N	2
30	13	3	\N	3
\.


--
-- Data for Name: patrol_runs; Type: TABLE DATA; Schema: public; Owner: guardadmin
--

COPY public.patrol_runs (id, patrol_template_id, guard_id, status, started_at, completed_at, created_at) FROM stdin;
1	3	1	Completed	\N	2026-07-10 21:04:34.026158	2026-07-10 21:01:49.027333
2	3	4	Completed	\N	2026-07-12 18:51:28.959268	2026-07-12 18:46:20.048935
3	2	3	Completed	\N	2026-07-13 10:28:00.171855	2026-07-12 18:46:25.688067
4	1	3	Completed	\N	2026-07-13 10:28:00.171855	2026-07-12 18:46:31.175803
5	3	3	Completed	\N	2026-07-13 10:28:00.171855	2026-07-12 18:49:54.094558
6	2	4	Completed	\N	2026-07-13 10:28:00.171855	2026-07-12 18:49:59.393196
7	1	4	Completed	\N	2026-07-13 10:28:00.171855	2026-07-12 18:50:03.538036
8	3	3	Completed	\N	2026-07-13 10:28:00.171855	2026-07-13 10:12:21.530558
9	2	4	Completed	\N	2026-07-13 10:28:00.171855	2026-07-13 10:12:33.799225
10	1	4	Completed	\N	2026-07-13 10:28:00.171855	2026-07-13 10:12:36.755197
11	3	4	Completed	\N	2026-07-13 10:32:10.474039	2026-07-13 10:29:59.600138
12	3	4	Completed	\N	2026-07-13 10:32:10.474039	2026-07-13 10:30:04.647901
13	3	4	Running	\N	\N	2026-07-13 10:32:20.031416
\.


--
-- Data for Name: patrol_template_details; Type: TABLE DATA; Schema: public; Owner: guardadmin
--

COPY public.patrol_template_details (id, patrol_template_id, checkpoint_id, sequence_no, expected_minutes) FROM stdin;
1	1	3	1	5
2	1	2	2	5
3	1	1	3	5
5	3	1	1	5
4	3	2	2	5
6	3	3	3	5
\.


--
-- Data for Name: patrol_templates; Type: TABLE DATA; Schema: public; Owner: guardadmin
--

COPY public.patrol_templates (id, patrol_code, patrol_name, company_id, description, expected_minutes, is_active, created_at, updated_at) FROM stdin;
1	P001	Night Patrol	\N		60	t	2026-07-10 18:54:17.082985	2026-07-10 18:54:17.082996
2	P003	Night Patrol	\N		60	t	2026-07-10 19:29:28.78874	2026-07-10 19:29:28.788748
3	P002	Night Patrol	\N		60	t	2026-07-10 19:29:37.125867	2026-07-10 19:29:37.125875
\.


--
-- Name: checkpoints_id_seq; Type: SEQUENCE SET; Schema: public; Owner: guardadmin
--

SELECT pg_catalog.setval('public.checkpoints_id_seq', 3, true);


--
-- Name: companies_id_seq; Type: SEQUENCE SET; Schema: public; Owner: guardadmin
--

SELECT pg_catalog.setval('public.companies_id_seq', 2, true);


--
-- Name: devices_id_seq; Type: SEQUENCE SET; Schema: public; Owner: guardadmin
--

SELECT pg_catalog.setval('public.devices_id_seq', 1, true);


--
-- Name: guards_id_seq; Type: SEQUENCE SET; Schema: public; Owner: guardadmin
--

SELECT pg_catalog.setval('public.guards_id_seq', 4, true);


--
-- Name: patrol_logs_id_seq; Type: SEQUENCE SET; Schema: public; Owner: guardadmin
--

SELECT pg_catalog.setval('public.patrol_logs_id_seq', 30, true);


--
-- Name: patrol_runs_id_seq; Type: SEQUENCE SET; Schema: public; Owner: guardadmin
--

SELECT pg_catalog.setval('public.patrol_runs_id_seq', 13, true);


--
-- Name: patrol_template_details_id_seq; Type: SEQUENCE SET; Schema: public; Owner: guardadmin
--

SELECT pg_catalog.setval('public.patrol_template_details_id_seq', 6, true);


--
-- Name: patrol_templates_id_seq; Type: SEQUENCE SET; Schema: public; Owner: guardadmin
--

SELECT pg_catalog.setval('public.patrol_templates_id_seq', 4, true);


--
-- Name: alembic_version alembic_version_pkc; Type: CONSTRAINT; Schema: public; Owner: guardadmin
--

ALTER TABLE ONLY public.alembic_version
    ADD CONSTRAINT alembic_version_pkc PRIMARY KEY (version_num);


--
-- Name: checkpoints checkpoints_checkpoint_code_key; Type: CONSTRAINT; Schema: public; Owner: guardadmin
--

ALTER TABLE ONLY public.checkpoints
    ADD CONSTRAINT checkpoints_checkpoint_code_key UNIQUE (checkpoint_code);


--
-- Name: checkpoints checkpoints_pkey; Type: CONSTRAINT; Schema: public; Owner: guardadmin
--

ALTER TABLE ONLY public.checkpoints
    ADD CONSTRAINT checkpoints_pkey PRIMARY KEY (id);


--
-- Name: companies companies_company_code_key; Type: CONSTRAINT; Schema: public; Owner: guardadmin
--

ALTER TABLE ONLY public.companies
    ADD CONSTRAINT companies_company_code_key UNIQUE (company_code);


--
-- Name: companies companies_pkey; Type: CONSTRAINT; Schema: public; Owner: guardadmin
--

ALTER TABLE ONLY public.companies
    ADD CONSTRAINT companies_pkey PRIMARY KEY (id);


--
-- Name: devices devices_android_id_key; Type: CONSTRAINT; Schema: public; Owner: guardadmin
--

ALTER TABLE ONLY public.devices
    ADD CONSTRAINT devices_android_id_key UNIQUE (android_id);


--
-- Name: devices devices_device_code_key; Type: CONSTRAINT; Schema: public; Owner: guardadmin
--

ALTER TABLE ONLY public.devices
    ADD CONSTRAINT devices_device_code_key UNIQUE (device_code);


--
-- Name: devices devices_imei_key; Type: CONSTRAINT; Schema: public; Owner: guardadmin
--

ALTER TABLE ONLY public.devices
    ADD CONSTRAINT devices_imei_key UNIQUE (imei);


--
-- Name: devices devices_pkey; Type: CONSTRAINT; Schema: public; Owner: guardadmin
--

ALTER TABLE ONLY public.devices
    ADD CONSTRAINT devices_pkey PRIMARY KEY (id);


--
-- Name: guards guards_guard_code_key; Type: CONSTRAINT; Schema: public; Owner: guardadmin
--

ALTER TABLE ONLY public.guards
    ADD CONSTRAINT guards_guard_code_key UNIQUE (guard_code);


--
-- Name: guards guards_pkey; Type: CONSTRAINT; Schema: public; Owner: guardadmin
--

ALTER TABLE ONLY public.guards
    ADD CONSTRAINT guards_pkey PRIMARY KEY (id);


--
-- Name: patrol_logs patrol_logs_pkey; Type: CONSTRAINT; Schema: public; Owner: guardadmin
--

ALTER TABLE ONLY public.patrol_logs
    ADD CONSTRAINT patrol_logs_pkey PRIMARY KEY (id);


--
-- Name: patrol_runs patrol_runs_pkey; Type: CONSTRAINT; Schema: public; Owner: guardadmin
--

ALTER TABLE ONLY public.patrol_runs
    ADD CONSTRAINT patrol_runs_pkey PRIMARY KEY (id);


--
-- Name: patrol_template_details patrol_template_details_pkey; Type: CONSTRAINT; Schema: public; Owner: guardadmin
--

ALTER TABLE ONLY public.patrol_template_details
    ADD CONSTRAINT patrol_template_details_pkey PRIMARY KEY (id);


--
-- Name: patrol_templates patrol_templates_patrol_code_key; Type: CONSTRAINT; Schema: public; Owner: guardadmin
--

ALTER TABLE ONLY public.patrol_templates
    ADD CONSTRAINT patrol_templates_patrol_code_key UNIQUE (patrol_code);


--
-- Name: patrol_templates patrol_templates_pkey; Type: CONSTRAINT; Schema: public; Owner: guardadmin
--

ALTER TABLE ONLY public.patrol_templates
    ADD CONSTRAINT patrol_templates_pkey PRIMARY KEY (id);


--
-- Name: ix_checkpoints_id; Type: INDEX; Schema: public; Owner: guardadmin
--

CREATE INDEX ix_checkpoints_id ON public.checkpoints USING btree (id);


--
-- Name: ix_companies_id; Type: INDEX; Schema: public; Owner: guardadmin
--

CREATE INDEX ix_companies_id ON public.companies USING btree (id);


--
-- Name: ix_devices_id; Type: INDEX; Schema: public; Owner: guardadmin
--

CREATE INDEX ix_devices_id ON public.devices USING btree (id);


--
-- Name: ix_guards_id; Type: INDEX; Schema: public; Owner: guardadmin
--

CREATE INDEX ix_guards_id ON public.guards USING btree (id);


--
-- Name: ix_patrol_logs_id; Type: INDEX; Schema: public; Owner: guardadmin
--

CREATE INDEX ix_patrol_logs_id ON public.patrol_logs USING btree (id);


--
-- Name: ix_patrol_runs_id; Type: INDEX; Schema: public; Owner: guardadmin
--

CREATE INDEX ix_patrol_runs_id ON public.patrol_runs USING btree (id);


--
-- Name: ix_patrol_template_details_id; Type: INDEX; Schema: public; Owner: guardadmin
--

CREATE INDEX ix_patrol_template_details_id ON public.patrol_template_details USING btree (id);


--
-- Name: ix_patrol_templates_id; Type: INDEX; Schema: public; Owner: guardadmin
--

CREATE INDEX ix_patrol_templates_id ON public.patrol_templates USING btree (id);


--
-- Name: checkpoints checkpoints_company_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: guardadmin
--

ALTER TABLE ONLY public.checkpoints
    ADD CONSTRAINT checkpoints_company_id_fkey FOREIGN KEY (company_id) REFERENCES public.companies(id);


--
-- Name: devices devices_guard_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: guardadmin
--

ALTER TABLE ONLY public.devices
    ADD CONSTRAINT devices_guard_id_fkey FOREIGN KEY (guard_id) REFERENCES public.guards(id);


--
-- Name: patrol_logs patrol_logs_checkpoint_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: guardadmin
--

ALTER TABLE ONLY public.patrol_logs
    ADD CONSTRAINT patrol_logs_checkpoint_id_fkey FOREIGN KEY (checkpoint_id) REFERENCES public.checkpoints(id);


--
-- Name: patrol_logs patrol_logs_patrol_run_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: guardadmin
--

ALTER TABLE ONLY public.patrol_logs
    ADD CONSTRAINT patrol_logs_patrol_run_id_fkey FOREIGN KEY (patrol_run_id) REFERENCES public.patrol_runs(id);


--
-- Name: patrol_runs patrol_runs_guard_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: guardadmin
--

ALTER TABLE ONLY public.patrol_runs
    ADD CONSTRAINT patrol_runs_guard_id_fkey FOREIGN KEY (guard_id) REFERENCES public.guards(id);


--
-- Name: patrol_runs patrol_runs_patrol_template_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: guardadmin
--

ALTER TABLE ONLY public.patrol_runs
    ADD CONSTRAINT patrol_runs_patrol_template_id_fkey FOREIGN KEY (patrol_template_id) REFERENCES public.patrol_templates(id);


--
-- Name: patrol_template_details patrol_template_details_checkpoint_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: guardadmin
--

ALTER TABLE ONLY public.patrol_template_details
    ADD CONSTRAINT patrol_template_details_checkpoint_id_fkey FOREIGN KEY (checkpoint_id) REFERENCES public.checkpoints(id);


--
-- Name: patrol_template_details patrol_template_details_patrol_template_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: guardadmin
--

ALTER TABLE ONLY public.patrol_template_details
    ADD CONSTRAINT patrol_template_details_patrol_template_id_fkey FOREIGN KEY (patrol_template_id) REFERENCES public.patrol_templates(id);


--
-- Name: patrol_templates patrol_templates_company_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: guardadmin
--

ALTER TABLE ONLY public.patrol_templates
    ADD CONSTRAINT patrol_templates_company_id_fkey FOREIGN KEY (company_id) REFERENCES public.companies(id);


--
-- PostgreSQL database dump complete
--

\unrestrict 1K2yuElWA9h2ZAlgb4WGesZ8AVeVf3YBAnd9i1hS4O4yFzrmDZJvQunV93buq0J

