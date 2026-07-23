--
-- PostgreSQL database dump
--

\restrict OtiTT0BKVo5x2ypf8vTvcmOCKctg9PDDdkwSEPGZuM80P10mOh2spS2d9RiQpo1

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
-- Name: alerts; Type: TABLE; Schema: public; Owner: guardadmin
--

CREATE TABLE public.alerts (
    id integer NOT NULL,
    alert_type character varying(50) NOT NULL,
    title character varying(200) NOT NULL,
    message character varying(500) NOT NULL,
    severity character varying(20) NOT NULL,
    is_read boolean NOT NULL,
    created_at timestamp without time zone NOT NULL
);


ALTER TABLE public.alerts OWNER TO guardadmin;

--
-- Name: alerts_id_seq; Type: SEQUENCE; Schema: public; Owner: guardadmin
--

CREATE SEQUENCE public.alerts_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.alerts_id_seq OWNER TO guardadmin;

--
-- Name: alerts_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: guardadmin
--

ALTER SEQUENCE public.alerts_id_seq OWNED BY public.alerts.id;


--
-- Name: audit_logs; Type: TABLE; Schema: public; Owner: guardadmin
--

CREATE TABLE public.audit_logs (
    id integer NOT NULL,
    user_id integer,
    username character varying(100),
    action character varying(50) NOT NULL,
    module character varying(100) NOT NULL,
    record_id integer,
    description text,
    ip_address character varying(45),
    created_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP
);


ALTER TABLE public.audit_logs OWNER TO guardadmin;

--
-- Name: audit_logs_id_seq; Type: SEQUENCE; Schema: public; Owner: guardadmin
--

CREATE SEQUENCE public.audit_logs_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.audit_logs_id_seq OWNER TO guardadmin;

--
-- Name: audit_logs_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: guardadmin
--

ALTER SEQUENCE public.audit_logs_id_seq OWNED BY public.audit_logs.id;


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
-- Name: permissions; Type: TABLE; Schema: public; Owner: guardadmin
--

CREATE TABLE public.permissions (
    id integer NOT NULL,
    permission_name character varying(100) NOT NULL,
    description character varying(200)
);


ALTER TABLE public.permissions OWNER TO guardadmin;

--
-- Name: permissions_id_seq; Type: SEQUENCE; Schema: public; Owner: guardadmin
--

CREATE SEQUENCE public.permissions_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.permissions_id_seq OWNER TO guardadmin;

--
-- Name: permissions_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: guardadmin
--

ALTER SEQUENCE public.permissions_id_seq OWNED BY public.permissions.id;


--
-- Name: role_permissions; Type: TABLE; Schema: public; Owner: guardadmin
--

CREATE TABLE public.role_permissions (
    role_id integer NOT NULL,
    permission_id integer NOT NULL
);


ALTER TABLE public.role_permissions OWNER TO guardadmin;

--
-- Name: roles; Type: TABLE; Schema: public; Owner: guardadmin
--

CREATE TABLE public.roles (
    id integer NOT NULL,
    role_name character varying(50) NOT NULL,
    description character varying(200)
);


ALTER TABLE public.roles OWNER TO guardadmin;

--
-- Name: roles_id_seq; Type: SEQUENCE; Schema: public; Owner: guardadmin
--

CREATE SEQUENCE public.roles_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.roles_id_seq OWNER TO guardadmin;

--
-- Name: roles_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: guardadmin
--

ALTER SEQUENCE public.roles_id_seq OWNED BY public.roles.id;


--
-- Name: system_settings; Type: TABLE; Schema: public; Owner: guardadmin
--

CREATE TABLE public.system_settings (
    id integer NOT NULL,
    setting_key character varying(100) NOT NULL,
    setting_value character varying(500),
    created_at timestamp with time zone DEFAULT now(),
    updated_at timestamp with time zone DEFAULT now()
);


ALTER TABLE public.system_settings OWNER TO guardadmin;

--
-- Name: system_settings_id_seq; Type: SEQUENCE; Schema: public; Owner: guardadmin
--

CREATE SEQUENCE public.system_settings_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.system_settings_id_seq OWNER TO guardadmin;

--
-- Name: system_settings_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: guardadmin
--

ALTER SEQUENCE public.system_settings_id_seq OWNED BY public.system_settings.id;


--
-- Name: user_roles; Type: TABLE; Schema: public; Owner: guardadmin
--

CREATE TABLE public.user_roles (
    id integer NOT NULL,
    user_id integer NOT NULL,
    role_id integer NOT NULL
);


ALTER TABLE public.user_roles OWNER TO guardadmin;

--
-- Name: user_roles_id_seq; Type: SEQUENCE; Schema: public; Owner: guardadmin
--

CREATE SEQUENCE public.user_roles_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.user_roles_id_seq OWNER TO guardadmin;

--
-- Name: user_roles_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: guardadmin
--

ALTER SEQUENCE public.user_roles_id_seq OWNED BY public.user_roles.id;


--
-- Name: users; Type: TABLE; Schema: public; Owner: guardadmin
--

CREATE TABLE public.users (
    id integer NOT NULL,
    username character varying(50) NOT NULL,
    password_hash character varying(255) NOT NULL,
    full_name character varying(150) NOT NULL,
    email character varying(150),
    phone character varying(30),
    role character varying(30) NOT NULL,
    is_active boolean NOT NULL,
    last_login timestamp without time zone,
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone NOT NULL
);


ALTER TABLE public.users OWNER TO guardadmin;

--
-- Name: users_id_seq; Type: SEQUENCE; Schema: public; Owner: guardadmin
--

CREATE SEQUENCE public.users_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.users_id_seq OWNER TO guardadmin;

--
-- Name: users_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: guardadmin
--

ALTER SEQUENCE public.users_id_seq OWNED BY public.users.id;


--
-- Name: alerts id; Type: DEFAULT; Schema: public; Owner: guardadmin
--

ALTER TABLE ONLY public.alerts ALTER COLUMN id SET DEFAULT nextval('public.alerts_id_seq'::regclass);


--
-- Name: audit_logs id; Type: DEFAULT; Schema: public; Owner: guardadmin
--

ALTER TABLE ONLY public.audit_logs ALTER COLUMN id SET DEFAULT nextval('public.audit_logs_id_seq'::regclass);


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
-- Name: permissions id; Type: DEFAULT; Schema: public; Owner: guardadmin
--

ALTER TABLE ONLY public.permissions ALTER COLUMN id SET DEFAULT nextval('public.permissions_id_seq'::regclass);


--
-- Name: roles id; Type: DEFAULT; Schema: public; Owner: guardadmin
--

ALTER TABLE ONLY public.roles ALTER COLUMN id SET DEFAULT nextval('public.roles_id_seq'::regclass);


--
-- Name: system_settings id; Type: DEFAULT; Schema: public; Owner: guardadmin
--

ALTER TABLE ONLY public.system_settings ALTER COLUMN id SET DEFAULT nextval('public.system_settings_id_seq'::regclass);


--
-- Name: user_roles id; Type: DEFAULT; Schema: public; Owner: guardadmin
--

ALTER TABLE ONLY public.user_roles ALTER COLUMN id SET DEFAULT nextval('public.user_roles_id_seq'::regclass);


--
-- Name: users id; Type: DEFAULT; Schema: public; Owner: guardadmin
--

ALTER TABLE ONLY public.users ALTER COLUMN id SET DEFAULT nextval('public.users_id_seq'::regclass);


--
-- Data for Name: alembic_version; Type: TABLE DATA; Schema: public; Owner: guardadmin
--

COPY public.alembic_version (version_num) FROM stdin;
a43e5367e78c
\.


--
-- Data for Name: alerts; Type: TABLE DATA; Schema: public; Owner: guardadmin
--

COPY public.alerts (id, alert_type, title, message, severity, is_read, created_at) FROM stdin;
1	System	System Started	Alert Engine Working	Info	f	2026-07-16 18:08:23.652403
2	Patrol	Patrol Completed	Patrol #18 completed successfully	Info	f	2026-07-17 09:09:25.893483
3	Patrol	Patrol Completed	Patrol #19 completed successfully	Info	f	2026-07-17 09:55:12.713799
4	Patrol	Patrol Completed	Patrol #22 completed successfully	Info	f	2026-07-17 20:48:13.255132
5	Patrol	Patrol Completed	Patrol #20 completed successfully	Info	f	2026-07-17 20:48:30.03803
6	Patrol	Patrol Completed	Patrol #23 completed successfully	Info	f	2026-07-17 21:44:03.4458
7	Patrol	Patrol Completed	Patrol #26 completed successfully	Info	f	2026-07-22 18:19:51.765487
8	Patrol	Patrol Completed	Main Admin night patrol completed successfully by test3	Info	f	2026-07-22 20:23:02.008527
9	Patrol	Patrol Completed	Patrol #27 completed successfully	Info	f	2026-07-22 20:23:57.716569
10	Patrol	Patrol Completed	Patrol #29 completed successfully	Info	f	2026-07-22 20:42:41.445192
11	Patrol	Patrol Completed	Patrol #30 completed successfully	Info	f	2026-07-22 20:58:52.89808
12	Patrol	Patrol Completed	Patrol #31 completed successfully	Info	f	2026-07-22 21:11:45.153306
13	Patrol	Patrol Completed	Patrol #32 completed successfully	Info	f	2026-07-22 21:17:14.723499
14	Patrol	Patrol Completed	Patrol #33 completed successfully	Info	f	2026-07-22 21:26:18.456658
\.


--
-- Data for Name: audit_logs; Type: TABLE DATA; Schema: public; Owner: guardadmin
--

COPY public.audit_logs (id, user_id, username, action, module, record_id, description, ip_address, created_at) FROM stdin;
1	\N	admin	CREATE	Checkpoint	9	Created checkpoint 'Datecenter2'	10.0.1.1	2026-07-17 21:56:26.083929
2	\N	admin	UPDATE	Checkpoint	7	Updated checkpoint 'Datecenter2'	10.0.1.1	2026-07-17 22:10:54.285282
3	\N	admin	UPDATE	Checkpoint	3	Updated checkpoint 'Warehouse1'	10.0.1.1	2026-07-17 22:11:12.68577
4	\N	admin	CREATE	Checkpoint	10	Created checkpoint 'Parking1'	10.0.1.1	2026-07-17 22:11:29.048911
5	\N	admin	DELETE	Checkpoint	10	Deleted checkpoint 'Parking1'	10.0.1.1	2026-07-17 22:11:32.772416
6	\N	admin	UPDATE	Checkpoint	7	Updated checkpoint 'Datecenter2'	10.0.1.1	2026-07-22 17:58:45.983612
7	\N	admin	UPDATE	Checkpoint	7	Updated checkpoint 'Datecenter2'	10.0.1.1	2026-07-22 17:59:36.656082
8	\N	admin	UPDATE	Checkpoint	7	Updated checkpoint 'Datecenter2'	10.0.1.1	2026-07-22 18:05:25.774075
\.


--
-- Data for Name: checkpoints; Type: TABLE DATA; Schema: public; Owner: guardadmin
--

COPY public.checkpoints (id, checkpoint_code, checkpoint_name, company_id, location, qr_code, nfc_uid, rfid_uid, notes, is_active, created_at, updated_at, latitude, longitude) FROM stdin;
2	CP002	Main Sterait	\N	Factory	checkpoint_2.png				t	2026-07-08 08:34:03.059817	2026-07-08 08:34:03.098596	30.12555	31.2365
1	CP000	Gate	\N	Factory					t	2026-07-08 06:38:37.784997	2026-07-17 22:02:21.701066	30.12345	31.23456
3	CP003	Warehouse1	\N	Store	checkpoint_3.png				t	2026-07-08 13:35:37.652847	2026-07-17 22:11:12.681161	30.1282	31.2389
7	CP004	Datecenter2	\N	Admin	checkpoint_7.png				t	2026-07-17 21:12:16.448959	2026-07-17 22:10:54.27888	30.12555	31.2365
\.


--
-- Data for Name: companies; Type: TABLE DATA; Schema: public; Owner: guardadmin
--

COPY public.companies (id, company_code, company_name, address, contact_person, mobile, email, logo, is_active, created_at, updated_at) FROM stdin;
1	C001	ABC Security	Cairo	ATEF WAKED	01012345678	atefwakd@gmail.com		t	2026-07-07 21:14:55.434821	2026-07-14 20:43:00.073883
\.


--
-- Data for Name: devices; Type: TABLE DATA; Schema: public; Owner: guardadmin
--

COPY public.devices (id, device_code, imei, android_id, model, guard_id, battery, is_online, latitude, longitude, last_seen, last_ip, android_version, app_version) FROM stdin;
1	D001	123456789012345	ANDROID001	Samsung A15	1	91	t	30.126	31.245	2026-07-12 07:53:47.883938	\N	\N	\N
\.


--
-- Data for Name: guards; Type: TABLE DATA; Schema: public; Owner: guardadmin
--

COPY public.guards (id, guard_code, full_name, national_id, mobile, email, company, branch, department, shift, job_title, hire_date, photo, qr_code, nfc_uid, rfid_uid, is_active, notes, created_at, updated_at) FROM stdin;
1	G001	Guard Test1		01000157286		ksa					\N	392a84ae-cc8f-43c7-82b3-5965db37f11a.JPG				t		2026-07-06 14:04:59.934576	2026-07-07 20:12:54.574587
3	G002	Guard Test2				ksa					\N	b5123904-7cdc-4dcc-be9d-c545e8d24598.JPG				t		2026-07-07 18:47:28.016133	2026-07-12 20:21:47.796528
4	G003	test3		01012345678		ksa					\N					t		2026-07-11 19:17:09.342716	2026-07-14 20:47:40.365565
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
31	15	1	\N	1
32	15	2	\N	2
33	15	3	\N	3
34	16	3	2026-07-15 10:10:35.308072	1
35	16	2	2026-07-15 10:22:37.239826	2
36	16	1	2026-07-15 10:22:43.950817	3
37	18	1	2026-07-17 09:06:58.121022	1
38	18	2	2026-07-17 09:09:24.969656	2
39	18	3	2026-07-17 09:09:25.867765	3
40	19	1	2026-07-17 09:55:10.50588	1
41	19	2	2026-07-17 09:55:11.679885	2
42	19	3	2026-07-17 09:55:12.680095	3
46	22	1	2026-07-17 20:48:10.503086	1
47	22	2	2026-07-17 20:48:11.839075	2
48	22	3	2026-07-17 20:48:13.231342	3
43	20	1	2026-07-17 20:48:27.689764	1
44	20	2	2026-07-17 20:48:29.072049	2
45	20	3	2026-07-17 20:48:30.022346	3
49	23	7	2026-07-17 21:44:00.632796	1
50	23	3	2026-07-17 21:44:01.492338	2
51	23	2	2026-07-17 21:44:02.495962	3
52	23	1	2026-07-17 21:44:03.422084	4
53	26	7	2026-07-22 18:05:14.203458	1
54	26	3	2026-07-22 18:19:49.624175	2
55	26	2	2026-07-22 18:19:50.863045	3
56	26	1	2026-07-22 18:19:51.732028	4
57	27	7	2026-07-22 19:00:17.336182	1
61	28	7	2026-07-22 20:09:35.698129	1
62	28	3	2026-07-22 20:18:21.926486	2
63	28	2	2026-07-22 20:21:42.256979	3
64	28	1	2026-07-22 20:23:01.994877	4
58	27	3	2026-07-22 20:23:56.878605	2
59	27	2	2026-07-22 20:23:57.181605	3
60	27	1	2026-07-22 20:23:57.693752	4
65	29	7	2026-07-22 20:33:46.133452	1
66	29	3	2026-07-22 20:42:39.57356	2
67	29	2	2026-07-22 20:42:40.32046	3
68	29	1	2026-07-22 20:42:41.414672	4
69	30	7	2026-07-22 20:50:17.490696	1
70	30	3	2026-07-22 20:58:51.931314	2
71	30	2	2026-07-22 20:58:52.529861	3
72	30	1	2026-07-22 20:58:52.865964	4
73	31	7	2026-07-22 21:11:43.492661	1
74	31	3	2026-07-22 21:11:44.331925	2
75	31	2	2026-07-22 21:11:44.677409	3
76	31	1	2026-07-22 21:11:45.134531	4
77	32	7	2026-07-22 21:17:13.906215	1
78	32	3	2026-07-22 21:17:14.292701	2
79	32	2	2026-07-22 21:17:14.671181	3
80	32	1	2026-07-22 21:17:14.705353	4
81	33	7	2026-07-22 21:22:34.803771	1
82	33	3	2026-07-22 21:26:10.373441	2
83	33	2	2026-07-22 21:26:17.299282	3
84	33	1	2026-07-22 21:26:18.435034	4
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
14	2	1	Completed	2026-07-15 07:05:47.396185	2026-07-15 07:05:55.40029	2026-07-15 07:05:47.403353
13	3	4	Completed	\N	2026-07-15 07:05:59.568087	2026-07-13 10:32:20.031416
15	3	1	Completed	2026-07-15 07:22:39.397837	2026-07-15 07:22:55.205635	2026-07-15 07:22:39.414744
16	1	3	Completed	2026-07-15 09:48:44.612412	2026-07-15 10:22:43.954481	2026-07-15 09:48:44.628739
17	2	1	Completed	2026-07-17 08:58:20.602711	2026-07-17 08:58:27.745948	2026-07-17 08:58:20.619116
18	3	4	Completed	2026-07-17 09:06:53.439608	2026-07-17 09:09:25.874426	2026-07-17 09:06:53.510594
19	3	4	Completed	2026-07-17 09:25:42.221136	2026-07-17 09:55:12.685832	2026-07-17 09:25:42.23743
22	3	1	Completed	2026-07-17 20:47:17.667992	2026-07-17 20:48:13.237198	2026-07-17 20:47:17.675057
20	3	4	Completed	2026-07-17 09:56:54.514007	2026-07-17 20:48:30.029203	2026-07-17 09:56:54.518834
23	5	1	Completed	2026-07-17 21:43:55.617983	2026-07-17 21:44:03.428063	2026-07-17 21:43:55.623719
26	5	1	Completed	2026-07-20 20:08:35.970711	2026-07-22 18:19:51.73776	2026-07-20 20:08:35.988865
28	5	4	Completed	2026-07-22 20:09:30.938741	2026-07-22 20:23:02.002399	2026-07-22 20:09:30.956104
27	5	3	Completed	2026-07-22 18:59:28.206999	2026-07-22 20:23:57.699534	2026-07-22 18:59:28.224883
29	5	4	Completed	2026-07-22 20:29:36.308326	2026-07-22 20:42:41.424332	2026-07-22 20:29:36.314344
30	5	1	Completed	2026-07-22 20:48:52.605516	2026-07-22 20:58:52.875354	2026-07-22 20:48:52.63059
31	5	4	Completed	2026-07-22 21:10:10.826503	2026-07-22 21:11:45.144302	2026-07-22 21:10:10.85145
32	5	3	Completed	2026-07-22 21:17:10.574438	2026-07-22 21:17:14.714728	2026-07-22 21:17:10.580821
33	5	1	Completed	2026-07-22 21:22:31.052398	2026-07-22 21:26:18.445298	2026-07-22 21:22:31.077407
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
7	5	7	1	5
8	5	3	2	5
9	5	2	3	5
10	5	1	4	5
12	2	1	1	5
13	2	2	2	5
14	2	3	3	5
15	1	7	4	5
16	2	7	4	5
\.


--
-- Data for Name: patrol_templates; Type: TABLE DATA; Schema: public; Owner: guardadmin
--

COPY public.patrol_templates (id, patrol_code, patrol_name, company_id, description, expected_minutes, is_active, created_at, updated_at) FROM stdin;
2	P003	Night Patrol	\N		60	t	2026-07-10 19:29:28.78874	2026-07-10 19:29:28.788748
3	P002	Night Patrol	\N		60	t	2026-07-10 19:29:37.125867	2026-07-10 19:29:37.125875
1	P001	Main factory night patrol	\N		60	t	2026-07-10 18:54:17.082985	2026-07-20 17:54:14.912402
5	P004	Main Admin night patrol	\N		60	t	2026-07-17 21:43:03.795461	2026-07-20 18:03:37.247865
\.


--
-- Data for Name: permissions; Type: TABLE DATA; Schema: public; Owner: guardadmin
--

COPY public.permissions (id, permission_name, description) FROM stdin;
1	dashboard.view	View Dashboard
2	guards.view	View Guards
3	guards.create	Create Guards
4	guards.edit	Edit Guards
5	guards.delete	Delete Guards
6	companies.view	View Companies
7	companies.create	Create Companies
8	companies.edit	Edit Companies
9	companies.delete	Delete Companies
10	devices.view	View Devices
11	devices.create	Create Devices
12	devices.edit	Edit Devices
13	devices.delete	Delete Devices
14	checkpoints.view	View Checkpoints
15	checkpoints.create	Create Checkpoints
16	checkpoints.edit	Edit Checkpoints
17	checkpoints.delete	Delete Checkpoints
18	patrol_templates.view	View Patrol Templates
19	patrol_templates.create	Create Patrol Templates
20	patrol_templates.edit	Edit Patrol Templates
21	patrol_templates.delete	Delete Patrol Templates
22	reports.view	View Reports
23	users.view	View Users
24	users.create	Create Users
25	users.edit	Edit Users
26	users.delete	Delete Users
27	roles.view	View Roles
28	roles.create	Create Roles
29	roles.edit	Edit Roles
30	roles.delete	Delete Roles
31	permissions.view	View Permissions
32	permissions.edit	Edit Permissions
33	settings.view	View Settings
34	settings.edit	Edit Settings
\.


--
-- Data for Name: role_permissions; Type: TABLE DATA; Schema: public; Owner: guardadmin
--

COPY public.role_permissions (role_id, permission_id) FROM stdin;
\.


--
-- Data for Name: roles; Type: TABLE DATA; Schema: public; Owner: guardadmin
--

COPY public.roles (id, role_name, description) FROM stdin;
1	Admin	System Administrator
2	Supervisor	Patrol Supervisor
\.


--
-- Data for Name: system_settings; Type: TABLE DATA; Schema: public; Owner: guardadmin
--

COPY public.system_settings (id, setting_key, setting_value, created_at, updated_at) FROM stdin;
2	company_address		2026-07-19 18:52:45.32713+00	2026-07-19 18:52:45.32713+00
3	company_phone		2026-07-19 18:52:45.32713+00	2026-07-19 18:52:45.32713+00
4	company_email		2026-07-19 18:52:45.32713+00	2026-07-19 18:52:45.32713+00
5	company_website		2026-07-19 18:52:45.32713+00	2026-07-19 18:52:45.32713+00
6	company_logo		2026-07-19 18:52:45.32713+00	2026-07-19 18:52:45.32713+00
7	timezone	Africa/Cairo	2026-07-19 18:52:45.32713+00	2026-07-19 18:52:45.32713+00
8	language	en	2026-07-19 18:52:45.32713+00	2026-07-19 18:52:45.32713+00
9	date_format	%Y-%m-%d	2026-07-19 18:52:45.32713+00	2026-07-19 18:52:45.32713+00
10	time_format	%H:%M	2026-07-19 18:52:45.32713+00	2026-07-19 18:52:45.32713+00
11	map_provider	OpenStreetMap	2026-07-19 18:52:45.32713+00	2026-07-19 18:52:45.32713+00
12	default_latitude	30.0444	2026-07-19 18:52:45.32713+00	2026-07-19 18:52:45.32713+00
13	default_longitude	31.2357	2026-07-19 18:52:45.32713+00	2026-07-19 18:52:45.32713+00
14	default_zoom	15	2026-07-19 18:52:45.32713+00	2026-07-19 18:52:45.32713+00
15	maintenance_mode	false	2026-07-19 18:52:45.32713+00	2026-07-19 18:52:45.32713+00
1	company_name	GuardTour 	2026-07-19 18:52:45.32713+00	2026-07-19 19:38:56.800914+00
\.


--
-- Data for Name: user_roles; Type: TABLE DATA; Schema: public; Owner: guardadmin
--

COPY public.user_roles (id, user_id, role_id) FROM stdin;
\.


--
-- Data for Name: users; Type: TABLE DATA; Schema: public; Owner: guardadmin
--

COPY public.users (id, username, password_hash, full_name, email, phone, role, is_active, last_login, created_at, updated_at) FROM stdin;
3	Ahmed	$2b$12$7iGw/OETZ4EmwwWNh.MrLuWHp3AscHmqCFMDqlPtblrVZiV6svoqO	Ahmed Ragb	\N	\N	supervisor	t	\N	2026-07-14 17:37:29.181593	2026-07-14 17:37:29.181596
1	admin	$2b$12$zGJFXes/CYj1uhcRg.a86u6.cV4vR4ij0w/qvj8bZF5jQPRbwwJXi	Atef Waked	admin@guardtour.local	01002536011	admin	t	2026-07-18 07:31:26.357708	2026-07-14 16:44:37.735992	2026-07-18 07:31:26.358883
\.


--
-- Name: alerts_id_seq; Type: SEQUENCE SET; Schema: public; Owner: guardadmin
--

SELECT pg_catalog.setval('public.alerts_id_seq', 14, true);


--
-- Name: audit_logs_id_seq; Type: SEQUENCE SET; Schema: public; Owner: guardadmin
--

SELECT pg_catalog.setval('public.audit_logs_id_seq', 8, true);


--
-- Name: checkpoints_id_seq; Type: SEQUENCE SET; Schema: public; Owner: guardadmin
--

SELECT pg_catalog.setval('public.checkpoints_id_seq', 10, true);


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

SELECT pg_catalog.setval('public.patrol_logs_id_seq', 84, true);


--
-- Name: patrol_runs_id_seq; Type: SEQUENCE SET; Schema: public; Owner: guardadmin
--

SELECT pg_catalog.setval('public.patrol_runs_id_seq', 33, true);


--
-- Name: patrol_template_details_id_seq; Type: SEQUENCE SET; Schema: public; Owner: guardadmin
--

SELECT pg_catalog.setval('public.patrol_template_details_id_seq', 16, true);


--
-- Name: patrol_templates_id_seq; Type: SEQUENCE SET; Schema: public; Owner: guardadmin
--

SELECT pg_catalog.setval('public.patrol_templates_id_seq', 7, true);


--
-- Name: permissions_id_seq; Type: SEQUENCE SET; Schema: public; Owner: guardadmin
--

SELECT pg_catalog.setval('public.permissions_id_seq', 34, true);


--
-- Name: roles_id_seq; Type: SEQUENCE SET; Schema: public; Owner: guardadmin
--

SELECT pg_catalog.setval('public.roles_id_seq', 3, true);


--
-- Name: system_settings_id_seq; Type: SEQUENCE SET; Schema: public; Owner: guardadmin
--

SELECT pg_catalog.setval('public.system_settings_id_seq', 15, true);


--
-- Name: user_roles_id_seq; Type: SEQUENCE SET; Schema: public; Owner: guardadmin
--

SELECT pg_catalog.setval('public.user_roles_id_seq', 1, false);


--
-- Name: users_id_seq; Type: SEQUENCE SET; Schema: public; Owner: guardadmin
--

SELECT pg_catalog.setval('public.users_id_seq', 5, true);


--
-- Name: alembic_version alembic_version_pkc; Type: CONSTRAINT; Schema: public; Owner: guardadmin
--

ALTER TABLE ONLY public.alembic_version
    ADD CONSTRAINT alembic_version_pkc PRIMARY KEY (version_num);


--
-- Name: alerts alerts_pkey; Type: CONSTRAINT; Schema: public; Owner: guardadmin
--

ALTER TABLE ONLY public.alerts
    ADD CONSTRAINT alerts_pkey PRIMARY KEY (id);


--
-- Name: audit_logs audit_logs_pkey; Type: CONSTRAINT; Schema: public; Owner: guardadmin
--

ALTER TABLE ONLY public.audit_logs
    ADD CONSTRAINT audit_logs_pkey PRIMARY KEY (id);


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
-- Name: permissions permissions_permission_name_key; Type: CONSTRAINT; Schema: public; Owner: guardadmin
--

ALTER TABLE ONLY public.permissions
    ADD CONSTRAINT permissions_permission_name_key UNIQUE (permission_name);


--
-- Name: permissions permissions_pkey; Type: CONSTRAINT; Schema: public; Owner: guardadmin
--

ALTER TABLE ONLY public.permissions
    ADD CONSTRAINT permissions_pkey PRIMARY KEY (id);


--
-- Name: role_permissions role_permissions_pkey; Type: CONSTRAINT; Schema: public; Owner: guardadmin
--

ALTER TABLE ONLY public.role_permissions
    ADD CONSTRAINT role_permissions_pkey PRIMARY KEY (role_id, permission_id);


--
-- Name: roles roles_pkey; Type: CONSTRAINT; Schema: public; Owner: guardadmin
--

ALTER TABLE ONLY public.roles
    ADD CONSTRAINT roles_pkey PRIMARY KEY (id);


--
-- Name: roles roles_role_name_key; Type: CONSTRAINT; Schema: public; Owner: guardadmin
--

ALTER TABLE ONLY public.roles
    ADD CONSTRAINT roles_role_name_key UNIQUE (role_name);


--
-- Name: system_settings system_settings_pkey; Type: CONSTRAINT; Schema: public; Owner: guardadmin
--

ALTER TABLE ONLY public.system_settings
    ADD CONSTRAINT system_settings_pkey PRIMARY KEY (id);


--
-- Name: system_settings system_settings_setting_key_key; Type: CONSTRAINT; Schema: public; Owner: guardadmin
--

ALTER TABLE ONLY public.system_settings
    ADD CONSTRAINT system_settings_setting_key_key UNIQUE (setting_key);


--
-- Name: user_roles user_roles_pkey; Type: CONSTRAINT; Schema: public; Owner: guardadmin
--

ALTER TABLE ONLY public.user_roles
    ADD CONSTRAINT user_roles_pkey PRIMARY KEY (id);


--
-- Name: users users_pkey; Type: CONSTRAINT; Schema: public; Owner: guardadmin
--

ALTER TABLE ONLY public.users
    ADD CONSTRAINT users_pkey PRIMARY KEY (id);


--
-- Name: users users_username_key; Type: CONSTRAINT; Schema: public; Owner: guardadmin
--

ALTER TABLE ONLY public.users
    ADD CONSTRAINT users_username_key UNIQUE (username);


--
-- Name: idx_alert_date; Type: INDEX; Schema: public; Owner: guardadmin
--

CREATE INDEX idx_alert_date ON public.alerts USING btree (created_at);


--
-- Name: idx_alert_read; Type: INDEX; Schema: public; Owner: guardadmin
--

CREATE INDEX idx_alert_read ON public.alerts USING btree (is_read);


--
-- Name: idx_audit_created; Type: INDEX; Schema: public; Owner: guardadmin
--

CREATE INDEX idx_audit_created ON public.audit_logs USING btree (created_at DESC);


--
-- Name: idx_audit_module; Type: INDEX; Schema: public; Owner: guardadmin
--

CREATE INDEX idx_audit_module ON public.audit_logs USING btree (module);


--
-- Name: idx_audit_user; Type: INDEX; Schema: public; Owner: guardadmin
--

CREATE INDEX idx_audit_user ON public.audit_logs USING btree (user_id);


--
-- Name: ix_alerts_id; Type: INDEX; Schema: public; Owner: guardadmin
--

CREATE INDEX ix_alerts_id ON public.alerts USING btree (id);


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
-- Name: ix_system_settings_id; Type: INDEX; Schema: public; Owner: guardadmin
--

CREATE INDEX ix_system_settings_id ON public.system_settings USING btree (id);


--
-- Name: ix_user_roles_id; Type: INDEX; Schema: public; Owner: guardadmin
--

CREATE INDEX ix_user_roles_id ON public.user_roles USING btree (id);


--
-- Name: ix_users_id; Type: INDEX; Schema: public; Owner: guardadmin
--

CREATE INDEX ix_users_id ON public.users USING btree (id);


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
-- Name: role_permissions role_permissions_permission_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: guardadmin
--

ALTER TABLE ONLY public.role_permissions
    ADD CONSTRAINT role_permissions_permission_id_fkey FOREIGN KEY (permission_id) REFERENCES public.permissions(id) ON DELETE CASCADE;


--
-- Name: role_permissions role_permissions_role_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: guardadmin
--

ALTER TABLE ONLY public.role_permissions
    ADD CONSTRAINT role_permissions_role_id_fkey FOREIGN KEY (role_id) REFERENCES public.roles(id) ON DELETE CASCADE;


--
-- Name: user_roles user_roles_role_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: guardadmin
--

ALTER TABLE ONLY public.user_roles
    ADD CONSTRAINT user_roles_role_id_fkey FOREIGN KEY (role_id) REFERENCES public.roles(id) ON DELETE CASCADE;


--
-- Name: user_roles user_roles_user_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: guardadmin
--

ALTER TABLE ONLY public.user_roles
    ADD CONSTRAINT user_roles_user_id_fkey FOREIGN KEY (user_id) REFERENCES public.users(id) ON DELETE CASCADE;


--
-- PostgreSQL database dump complete
--

\unrestrict OtiTT0BKVo5x2ypf8vTvcmOCKctg9PDDdkwSEPGZuM80P10mOh2spS2d9RiQpo1

