-- 1. Белсенді және мұздатылған абонементтер тізімі
SELECT u.full_name, t.title AS tariff, s.end_date, s.remaining_freeze_days, s.status
FROM subscriptions s
JOIN clients c ON s.client_id = c.client_id
JOIN users u ON c.client_id = u.user_id
JOIN tariff_plans t ON s.tariff_id = t.tariff_id
WHERE s.status IN ('Active', 'Frozen');

-- 2. Жаттығулар кестесі және бос орындар саны
SELECT wc.class_id, wc.title, u.full_name AS trainer, wc.start_time,
       wc.max_capacity,
       COUNT(b.booking_id) AS booked_spots,
       (wc.max_capacity - COUNT(b.booking_id)) AS free_spots
FROM workout_classes wc
JOIN trainers tr ON wc.trainer_id = tr.trainer_id
JOIN users u ON tr.trainer_id = u.user_id
LEFT JOIN bookings b ON wc.class_id = b.class_id AND b.status = 'Confirmed'
GROUP BY wc.class_id, u.full_name;

-- 3. CrossFit (class_id = 1) жаттығуына күту парағы (кезек ретімен)
SELECT w.waitlist_id, u.full_name, u.phone, w.joined_at, w.status
FROM waitlist w
JOIN users u ON w.client_id = u.user_id
WHERE w.class_id = 1 AND w.status = 'Waiting'
ORDER BY w.joined_at ASC;

-- 4. Абонементтерді мұздату тарихы
SELECT u.full_name, fh.freeze_start, fh.freeze_end, fh.days_used
FROM freeze_history fh
JOIN subscriptions s ON fh.subscription_id = s.subscription_id
JOIN users u ON s.client_id = u.user_id;

-- 5. Ең танымал жаттығулар рейтингі
SELECT wc.title, COUNT(b.booking_id) AS total_bookings
FROM workout_classes wc
JOIN bookings b ON wc.class_id = b.class_id
WHERE b.status IN ('Confirmed', 'Attended')
GROUP BY wc.title
ORDER BY total_bookings DESC;
