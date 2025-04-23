-- Dummy Data For Milestone 2
-- Insert data into Location table
INSERT INTO Location (location_name, longitude, latitude) VALUES
('J. Paul Leonard Library', -122.4781, 37.7213),
('CS Lab', -122.4776, 37.7224),
('Burk Hall', -122.4767, 37.7219),
('Mashouf Wellness Center Gate 1', -122.4789, 37.7231),
('Student Services Building', -122.4772, 37.7226),
('Cesar Chavez Student Center', -122.4774, 37.7217),
('Admin Building', -122.4778, 37.7221),
('Humanities Building', -122.4769, 37.7214),
('Thornton Hall', -122.4783, 37.7225),
('Fine Arts Building', -122.4765, 37.7216);

-- Generate 100 User records with a stored procedure
DELIMITER //
CREATE PROCEDURE generate_users()
BEGIN
    DECLARE i INT DEFAULT 14;
    WHILE i <= 100 DO
        INSERT INTO User (username, email, first_name, last_name, profile_avatar, registration_flag, user_rating_buyer, user_rating_seller)
        VALUES (
            CONCAT('user', i),
            CONCAT('user', i, '@sfsu.edu'),
            CONCAT('FirstName', i),
            CONCAT('LastName', i),
            CONCAT('avatar', i, '.jpg'),
            IF(i % 10 = 0, 'N', 'Y'),
            ROUND(RAND() * 5, 2),
            ROUND(RAND() * 5, 2)
        );
        SET i = i + 1;
    END WHILE;
END //
DELIMITER ;

CALL generate_users();
DROP PROCEDURE generate_users;

-- Generate 100 Creds records for registered users
DELIMITER //
CREATE PROCEDURE generate_creds()
BEGIN
    DECLARE i INT DEFAULT 7;
    WHILE i <= 100 DO
        -- Only create credentials for registered users (registration_flag = 'Y')
        IF (SELECT registration_flag FROM User WHERE user_id = i and user_id not in (11,12,13)) = 'Y' THEN
            INSERT INTO Creds (user_id, email, password, password_hint)
            VALUES (
                i,
                (SELECT email FROM User WHERE user_id = i),
                CONCAT(SHA2('password', 256), i), -- Simulating hashed passwords
                CONCAT('Hint for user', i)
            );
        END IF;
        SET i = i + 1;
    END WHILE;
END //
DELIMITER ;

CALL generate_creds();
DROP PROCEDURE generate_creds;



