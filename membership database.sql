
CREATE TABLE plan_details(
    planType TEXT PRIMARY KEY,
    planPricePerMonth INTEGER,
    planPricePerYear INTEGER
    );

CREATE TABLE member_details (
    memberID INTEGER PRIMARY KEY,
    planType TEXT,

    memberForename TEXT,
    memberSurname TEXT,
    memberEmail TEXT,
    memberPhoneNumber TEXT,
    memberPassword TEXT,
    receiveEmailsChoice BOOL,
    planRenewalDate DATE,

    FOREIGN KEY (planType) REFERENCES plan_details(planType)
    );

INSERT INTO plan_details
VALUES(
    'Standard Plan',
    25,
    300
);

INSERT INTO plan_details
VALUES(
    'Premium Plan',
    50,
    600
);

INSERT INTO plan_details
VALUES(
    'Ultimate Plan',
    80,
    960
);

ALTER TABLE plan_details
RENAME COLUMN planType TO Plan_Type;

ALTER TABLE plan_details
RENAME COLUMN planPricePerMonth to Price_Per_Month;

ALTER TABLE plan_details
RENAME column planPricePerYear to Price_Per_Year;

ALTER TABLE member_details
rename column memberID to Member_ID;

ALTER TABLE member_details
rename column planType to Plan_Type;

alter table member_details
rename column memberForename to Member_Forename;

alter table member_details
rename column memberSurname to Member_Surname;

alter table member_details
rename column memberEmail to Member_Email;

/*drop deletes the column */
alter table member_details
drop column TEXT;

alter table member_details
rename column memberPhoneNumber to Member_Phone_Number;

alter table member_details
rename column memberPhoneNumber to Member_Phone_Number;

alter table member_details
rename column memberPassword to Member_Password;

alter table member_details
rename column ReceiveEmailsChoice to Receive_Emails;

alter table member_details
rename column planRenewalDate to Renewal_Date;