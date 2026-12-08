-- 1. Пайдаланушылар
CREATE TABLE users (
    user_id INTEGER PRIMARY KEY AUTOINCREMENT,
    full_name VARCHAR(100) NOT NULL,
    phone VARCHAR(20) UNIQUE NOT NULL,
    role VARCHAR(20) CHECK (role IN ('client', 'trainer', 'admin')) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 2. Клиенттер
CREATE TABLE clients (
    client_id INTEGER PRIMARY KEY REFERENCES users(user_id) ON DELETE CASCADE,
    birth_date DATE,
    qr_token VARCHAR(64) UNIQUE NOT NULL
);

-- 3. Жаттықтырушылар
CREATE TABLE trainers (
    trainer_id INTEGER PRIMARY KEY REFERENCES users(user_id) ON DELETE CASCADE,
    specialization VARCHAR(100) NOT NULL,
    experience_years INT DEFAULT 0
);

-- 4. Тарифтік жоспарлар
CREATE TABLE tariff_plans (
    tariff_id INTEGER PRIMARY KEY AUTOINCREMENT,
    title VARCHAR(100) NOT NULL,
    duration_days INT NOT NULL,
    max_freeze_days INT NOT NULL DEFAULT 0,
    price DECIMAL(10, 2) NOT NULL
);

-- 5. Абонементтер
CREATE TABLE subscriptions (
    subscription_id INTEGER PRIMARY KEY AUTOINCREMENT,
    client_id INT NOT NULL REFERENCES clients(client_id),
    tariff_id INT NOT NULL REFERENCES tariff_plans(tariff_id),
    start_date DATE NOT NULL,
    end_date DATE NOT NULL,
    remaining_freeze_days INT NOT NULL,
    status VARCHAR(20) CHECK (status IN ('Active', 'Frozen', 'Expired')) NOT NULL
);

-- 6. Мұздату тарихы
CREATE TABLE freeze_history (
    freeze_id INTEGER PRIMARY KEY AUTOINCREMENT,
    subscription_id INT NOT NULL REFERENCES subscriptions(subscription_id),
    freeze_start DATE NOT NULL,
    freeze_end DATE NOT NULL,
    days_used INT NOT NULL
);

-- 7. Топтық жаттығулар кестесі
CREATE TABLE workout_classes (
    class_id INTEGER PRIMARY KEY AUTOINCREMENT,
    trainer_id INT NOT NULL REFERENCES trainers(trainer_id),
    title VARCHAR(100) NOT NULL,
    start_time TIMESTAMP NOT NULL,
    end_time TIMESTAMP NOT NULL,
    room VARCHAR(50) NOT NULL,
    max_capacity INT NOT NULL CHECK (max_capacity > 0)
);

-- 8. Сабаққа жазылулар
CREATE TABLE bookings (
    booking_id INTEGER PRIMARY KEY AUTOINCREMENT,
    class_id INT NOT NULL REFERENCES workout_classes(class_id),
    client_id INT NOT NULL REFERENCES clients(client_id),
    booked_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    status VARCHAR(20) CHECK (status IN ('Confirmed', 'Cancelled', 'Attended')) NOT NULL,
    UNIQUE(class_id, client_id)
);

-- 9. Күту парағы (Waitlist)
CREATE TABLE waitlist (
    waitlist_id INTEGER PRIMARY KEY AUTOINCREMENT,
    class_id INT NOT NULL REFERENCES workout_classes(class_id),
    client_id INT NOT NULL REFERENCES clients(client_id),
    joined_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    status VARCHAR(20) CHECK (status IN ('Waiting', 'Promoted', 'Cancelled')) NOT NULL,
    UNIQUE(class_id, client_id)
);

-- ТЕСТ ДЕРЕКТЕРІ (INSERT)
INSERT INTO users (full_name, phone, role) VALUES
('Әлия Маратова', '+77075550101', 'client'),
('Асанов Дәурен', '+77011112233', 'client'),
('Нұрланова Сәуле', '+77054445566', 'client'),
('Төлегенов Мақсат', '+77029998877', 'client'),
('Бекболатов Арман', '+77778889900', 'client'),
('Ерлан Қасымов', '+77013334455', 'trainer'),
('Айдана Серікова', '+77076667788', 'trainer'),
('Әкімші Нұрлан', '+77001002030', 'admin');

INSERT INTO clients (client_id, birth_date, qr_token) VALUES
(1, '1999-05-14', 'FIT-2026-8849'),
(2, '1995-08-21', 'FIT-2026-1122'),
(3, '2001-02-10', 'FIT-2026-3344'),
(4, '1998-11-30', 'FIT-2026-5566'),
(5, '1997-07-19', 'FIT-2026-7788');

INSERT INTO trainers (trainer_id, specialization, experience_years) VALUES
(6, 'CrossFit және Йога', 6),
(7, 'Zumba және Пилатес', 4);

INSERT INTO tariff_plans (title, duration_days, max_freeze_days, price) VALUES
('1 Ай «Старт»', 30, 0, 18000),
('3 Ай «Оптима»', 90, 14, 45000),
('6 Ай «Бизнес»', 180, 30, 82000),
('12 Ай «VIP»', 365, 60, 145000),
('Студенттік 1 Ай', 30, 5, 14000);

INSERT INTO subscriptions (client_id, tariff_id, start_date, end_date, remaining_freeze_days, status) VALUES
(1, 2, '2026-12-01', '2027-03-08', 7, 'Frozen'),
(2, 3, '2026-11-01', '2027-04-30', 30, 'Active'),
(3, 2, '2026-12-05', '2027-03-05', 14, 'Active'),
(4, 4, '2026-10-01', '2027-10-01', 60, 'Active'),
(5, 1, '2026-11-01', '2026-12-01', 0, 'Expired');

INSERT INTO freeze_history (subscription_id, freeze_start, freeze_end, days_used) VALUES
(1, '2026-12-08', '2026-12-15', 7),
(2, '2026-11-10', '2026-11-15', 5),
(4, '2026-11-01', '2026-11-10', 10),
(3, '2026-12-06', '2026-12-08', 2),
(1, '2026-12-02', '2026-12-03', 1);

INSERT INTO workout_classes (trainer_id, title, start_time, end_time, room, max_capacity) VALUES
(6, 'CrossFit Intensive', '2026-12-08 19:30:00', '2026-12-08 20:30:00', '№1 Зал', 2),
(6, 'Кешкі Йога (Hatha)', '2026-12-08 18:00:00', '2026-12-08 19:00:00', '№2 Зал', 15),
(7, 'Zumba Dance', '2026-12-08 20:30:00', '2026-12-08 21:30:00', '№3 Зал', 20),
(7, 'Таңғы Пилатес', '2026-12-09 09:00:00', '2026-12-09 10:00:00', '№2 Зал', 12),
(6, 'Функционалды тренинг', '2026-12-09 18:30:00', '2026-12-09 19:30:00', '№1 Зал', 15);

INSERT INTO bookings (class_id, client_id, status) VALUES
(1, 2, 'Confirmed'),
(1, 3, 'Confirmed'),
(2, 2, 'Confirmed'),
(2, 4, 'Confirmed'),
(3, 3, 'Attended');

INSERT INTO waitlist (class_id, client_id, status) VALUES
(1, 4, 'Waiting'),
(1, 1, 'Waiting'),
(2, 5, 'Cancelled'),
(3, 2, 'Promoted'),
(4, 3, 'Waiting');
