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

INSERT INTO Product (prod_name, category_id, tags) VALUES
-- BOOKS
('Calculus: Early Transcendentals (8th Edition)', 1, 'textbook,math,calculus,stem'),
('Introduction to Computer Science with Python', 1, 'textbook,cs,programming,python'),
('Modern Physics for Engineers', 1, 'textbook,physics,engineering'),
('The Great Gatsby (Penguin Edition)', 1, 'novel,fiction,english,literature'),
('Organic Chemistry Lab Manual SFSU Edition', 1, 'textbook,chemistry,lab,manual,sfsu'),
('Psychology: An Introduction (15th Edition)', 1, 'textbook,psychology,social science'),
('World History: Patterns of Civilization', 1, 'textbook,history,humanities'),
('Financial Accounting Principles', 1, 'textbook,business,accounting,finance'),
('Effective Communication Skills in Business', 1, 'textbook,business,communication'),
('Biology: The Science of Life (7th Edition)', 1, 'textbook,biology,science,stem');


INSERT INTO Product (prod_name, category_id, tags) VALUES
-- FURNITURE
('Adjustable Computer Desk', 3, 'desk,study,furniture,dorm'),
('Twin Size Bed Frame with Storage', 3, 'bed,frame,bedroom,storage,dorm'),
('Compact Refrigerator 3.3 cu ft', 3, 'fridge,appliance,dorm,mini'),
('Folding Floor Chair', 3, 'chair,floor,foldable,dorm'),
('Bookshelf 5-Tier', 3, 'bookshelf,storage,books,dorm'),
( 'LED Desk Lamp with USB Charging Port', 3, 'lamp,lighting,desk,study'),
( 'Futon Sofa Bed', 3, 'futon,sofa,bed,furniture,dorm'),
( 'Ergonomic Mesh Office Chair', 3, 'chair,office,ergonomic,study'),
( 'Storage Ottoman with Tray', 3, 'ottoman,storage,furniture'),
( 'Bedside Nightstand with Drawer', 3, 'nightstand,bedroom,storage,furniture'),

-- ELECTRONICS
( 'Apple MacBook Air M2 (2023)', 2, 'laptop,apple,macbook,computer'),
( 'Dell XPS 15 Laptop', 2, 'laptop,dell,computer,windows'),
( 'iPad Pro 11-inch (4th generation)', 2, 'tablet,apple,ipad'),
( 'Samsung Galaxy S23 Ultra', 2, 'phone,samsung,android,smartphone'),
( 'Bose QuietComfort Earbuds II', 2, 'headphones,earbuds,bose,audio'),
( 'Nintendo Switch OLED', 2, 'gaming,nintendo,console,switch'),
( 'Logitech MX Master 3S Mouse', 2, 'mouse,logitech,computer,peripheral'),
( 'External SSD 1TB Samsung T7', 2, 'storage,ssd,samsung,external,drive'),
( 'Canon EOS Rebel T7 DSLR Camera', 2, 'camera,canon,dslr,photography'),
( 'Anker Power Bank 26800mAh', 2, 'charger,power bank,anker,battery');




