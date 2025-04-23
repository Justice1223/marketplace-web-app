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

-- Insert realistic Listings
INSERT INTO Listing (seller_id, prod_id, prod_images, inventory_count, selling_price, discount, header_text, details_text, prod_attribute, pickup_delivery_flag, pickup_loc_id, delivery_loc_id, verified, prod_condition, listing_date) VALUES
-- BOOKS
(12, 4, '["calculus_front.jpg", "calculus_back.jpg", "calculus_side.jpg"]', 1, 79.99, 0, 'Calculus: Early Transcendentals 8th Ed - Great Condition', 'Selling my Calculus textbook from last semester. Minimal highlighting and no writing. This is the official textbook for Math 226/227/228. ISBN: 978-1285741550. Save over 50% compared to the bookstore.', 
JSON_OBJECT(
  'author', 'James Stewart',
  'edition', '8th',
  'condition', 'Like New',
  'course', 'Math 226/227/228',
  'isbn', '978-1285741550'
), 'BOTH', 1, 3, 'Y', 'LIKE_NEW', '2025-03-15 14:23:45'),

(15, 5, '["python_textbook.jpg", "python_inside.jpg"]', 1, 49.99, 0, 'Intro to CS with Python - Required for CSC 210', 'Introduction to Computer Science with Python textbook. Used for one semester in CSC 210. Has some highlighting but in overall good condition. Save yourself some money!', 
JSON_OBJECT(
  'author', 'John Zelle',
  'edition', '3rd',
  'condition', 'Good',
  'course', 'CSC 210',
  'isbn', '978-1590282755'
), 'PICKUP', 2, NULL, 'Y', 'GOOD', '2025-03-25 09:17:22'),

(23, 8, '["ochem_lab.jpg", "ochem_notes.jpg"]', 1, 35.00, 15, 'Organic Chemistry Lab Manual - SFSU Custom Edition', 'SFSU custom edition of the Organic Chemistry lab manual. Required for Chem 340. Includes my notes which helped me get an A in the class! Some pages have highlighting.', 
JSON_OBJECT(
  'author', 'SFSU Chemistry Department',
  'edition', '2024 SFSU Custom',
  'condition', 'good',
  'course', 'Chem 340',
  'isbn', '978-SFSU-340-2024'
), 'PICKUP', 7, NULL, 'Y', 'GOOD', '2025-04-01 16:42:18'),

-- FURNITURE
(15, 15, '["bed_frame1.jpg", "bed_frame2.jpg", "bed_frame3.jpg", "bed_frame4.jpg"]', 1, 89.99, 0, 'Twin XL Bed Frame with Storage Drawers - Perfect for Dorm', 'Twin XL bed frame with 2 storage drawers underneath. Perfect for dorm or apartment living. Made of solid wood, very sturdy. I\'m graduating and need to sell before moving. Assembled dimensions: 39"W x 80"L x 14"H.', 
JSON_OBJECT(
  'material', 'Wood',
  'dimensions', '39"W x 80"L x 14"H',
  'color', 'Espresso Brown',
  'weight', '65 lbs',
  'condition', 'Good'
), 'PICKUP', 4, NULL, 'Y', 'GOOD', '2025-04-10 11:30:00'),

(17, 16, '["mini_fridge1.jpg", "mini_fridge2.jpg"]', 1, 75.00, 0, 'Mini Fridge 3.3 cu ft - Works Great', 'Compact refrigerator, perfect for dorm or apartment. 3.3 cubic feet with freezer compartment. Works perfectly. Moving out and don\'t need it anymore. Has small scratch on side (see pic 2).', 
JSON_OBJECT(
  'brand', 'Frigidaire',
  'model', 'FFPE3322UM',
  'color', 'Black',
  'dimensions', '18.5"W x 20.5"D x 33.5"H',
  'condition', 'Good'
), 'PICKUP', 4, NULL, 'Y', 'GOOD', '2025-03-30 15:22:17'),

(31, 19, '["desk_lamp.jpg", "lamp_on.jpg", "usb_port.jpg"]', 2, 22.50, 10, 'LED Desk Lamp with USB Charging Port - Dimmable', 'Modern LED desk lamp with 5 brightness levels and 5 color modes. Has built-in USB port for charging your phone. Touch controls. Barely used, works perfectly. Save your eyes during those late-night study sessions!', 
JSON_OBJECT(
  'brand', 'TaoTronics',
  'color', 'White',
  'features', 'Dimmable, USB charging, Touch control',
  'power', '9W LED',
  'condition', 'Like New'
), 'BOTH', 1, 3, 'Y', 'LIKE_NEW', '2025-04-02 19:10:45'),

-- ELECTRONICS
(17, 24, '["macbook_air_m2.jpg", "macbook_back.jpg", "macbook_specs.jpg", "macbook_keyboard.jpg"]', 1, 899.99, 0, 'Apple MacBook Air M2 (2023) - 8GB RAM, 256GB SSD', 'Selling my MacBook Air M2. Purchased in January 2024. Barely used as I mostly used my desktop. In perfect condition, no scratches. Midnight color. 8GB RAM, 256GB SSD. Battery cycle count: 34. Comes with original charger and box.', 
JSON_OBJECT(
  'brand', 'Apple',
  'model', 'MacBook Air M2 2023',
  'processor', 'Apple M2',
  'ram', '8GB',
  'storage', '256GB SSD',
  'condition', 'Like New'
), 'PICKUP', 1, NULL, 'Y', 'LIKE_NEW', '2025-04-15 09:30:12'),

(14, 28, '["bose_earbuds.jpg", "bose_case.jpg", "bose_box.jpg"]', 1, 179.00, 10, 'Bose QuietComfort Earbuds II - Noise Cancelling', 'Bose QuietComfort II noise cancelling earbuds. Purchased 4 months ago, work perfectly. Best noise cancellation on the market. Triple Black color. Includes all original ear tips, case, and box. Selling because I received AirPods as a gift.', 
JSON_OBJECT(
  'brand', 'Bose',
  'model', 'QuietComfort Earbuds II',
  'color', 'Triple Black',
  'features', 'Noise cancellation, Touch controls',
  'condition', 'Like New'
), 'BOTH', 1, 6, 'Y', 'LIKE_NEW', '2025-03-28 14:45:34'),

(22, 31, '["samsung_ssd.jpg", "ssd_speed_test.jpg"]', 1, 85.00, 5, 'Samsung T7 1TB External SSD - Super Fast', 'Samsung T7 1TB external SSD. Transfer speed up to 1,050 MB/s. USB 3.2 Gen 2. Blue color. Used for one semester for video editing projects, works perfectly. Includes USB-C to USB-C and USB-C to USB-A cables.', 
JSON_OBJECT(
  'brand', 'Samsung',
  'model', 'T7',
  'capacity', '1TB',
  'interface', 'USB 3.2 Gen 2',
  'condition', 'Good'
), 'BOTH', 2, 3, 'Y', 'GOOD', '2025-04-05 13:27:55');




