# PROTEX

**Smart Safety Jacket for Industrial Workers**

PROTEX is a student project for an IoT safety jacket. Its intended system combines ESP32 sensor collection, a FastAPI service, PostgreSQL storage and a Flutter supervisor app.

## Project structure

```text
protex/
├── app/                    Planned Flutter supervisor application
│   ├── assets/             UI concept preview
│   └── lib/features/       Auth, dashboard, workers, alerts, history
├── backend/                Planned FastAPI service
│   ├── app/api/routes/     API endpoints
│   ├── app/core/           Settings and authentication
│   ├── app/db/             Database connection
│   ├── app/models/         Database models
│   ├── app/schemas/        Request and response schemas
│   ├── app/services/       Application logic
│   ├── migrations/         Future migration files
│   └── tests/              Future API tests
├── database/
│   ├── schema/             PostgreSQL schema setup
│   ├── seeds/              Optional fictional demo data
│   └── tests/              Rollback test and read queries
├── docs/
│   ├── architecture/       System and data flow diagrams
│   ├── erd/                ERD sources and exports
│   ├── requirements/       Requirements documents
│   └── testing/            Test plans and reports
├── firmware/
│   └── esp32-protex/       ESP32 bench sketch and wiring guide
├── hardware/               Hardware planning notes
├── .env.example            Local configuration template
└── README.md
```

The backend and Flutter folders are prepared for future implementation. They do not yet contain a working API or mobile app. The app preview in `app/assets` is a design reference.

## Set up the database

Requires PostgreSQL 19. Create an empty database named `protex_db`, then use pgAdmin Query Tool connected to it:

1. Run `database/schema/001_setup.sql`.
2. Run `database/tests/001_database_test.sql`. Its temporary records are rolled back.
3. Optionally run `database/seeds/001_demo_data.sql` for fictional demo records. It commits three readings and a simulated SOS, so run it once on a clean setup.
4. Run `database/tests/002_read_queries.sql` to inspect records.

The schema creates eight tables in the `protex` schema. Review SQL before applying it to a database that already contains objects.

## ESP32 bench firmware

Open `firmware/esp32-protex/PROTEX.ino` in Arduino IDE. Choose **ESP32 Dev Module** and install the libraries listed in `firmware/esp32-protex/docs/SETUP.md`. The sketch reads a BME280 over I2C and prints JSON over USB Serial at 115200 baud. Health and battery values are marked as simulated.

The sketch does not yet connect to Wi-Fi, an API or PostgreSQL. It compiles for ESP32 Dev Module. Physical USB communication and sensor readings remain unverified. See `docs/firmware-test-report.md`.

## Status

- PostgreSQL schema, test SQL and fictional seed data prepared
- Eight entity ERD and architecture diagrams included
- ESP32 bench firmware compiles
- Physical board and sensor test pending
- Backend and mobile app implementation pending

## Data and safety

Demo readings are fictional and must not guide real worker safety decisions. Keep database passwords, API keys, personal data and PostgreSQL data-directory files out of this repository.
