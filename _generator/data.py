BASE='https://rgwebd.github.io/cobblawfirm/'
NAME='The Cobb Law Firm, P.A.'
GNAME='Mary Cobb Attorney at Law'
ATTY='Mary C. Cobb, Esq.'
PHONE='(904) 269-5800'; TEL='+19042695800'
STREET='431 Stowe Avenue'; CITY='Orange Park'; REGION='FL'; ZIP='32073'
ADDR='431 Stowe Ave, Orange Park, FL 32073'
LAT,LNG=30.1644812,-81.7035404
DIR=f'https://www.google.com/maps/dir/?api=1&destination={LAT},{LNG}'
GMAPS='https://www.google.com/maps/search/?api=1&query=Mary%20Cobb%20Attorney%20at%20Law%2C%20431%20Stowe%20Ave%2C%20Orange%20Park%2C%20FL%2032073'
BAR='https://www.floridabar.org/directories/find-mbr/profile/?num=23972'
OLD='https://cobblawoffices.com'
CHECKED='Nov 30, 2026'
# (id, tab label, short, icon, general description, items)
AREAS=[
 ('probate','Probate','Settling an estate after a death',
  'When someone dies, probate is the court process that confirms who will handle the estate, gathers what the person owned, pays valid debts and passes what is left to the people entitled to it. In Florida, the person the court appoints is called the personal representative.',
  ['Opening an estate with the court','Guidance for a personal representative','Wills that need to go through probate','Estates with no will (intestate)']),
 ('wills','Wills & Trusts','Putting who-gets-what in writing',
  'A will says who receives your property and who should handle your estate. A trust can hold property during your lifetime and pass it on later, often without a full probate case. Which tool fits depends on your family and what you own.',
  ['Last will and testament','Revocable (living) trusts','Updating older documents','Questions about which fits you']),
 ('planning','Estate Planning','A plan your family can follow',
  'Estate planning means deciding ahead of time who inherits, who can make decisions for you if you cannot, and how to make things easier for the people you leave behind. The firm describes its focus as basic estate planning.',
  ['Wills and trusts together','Choosing who will be in charge','Beneficiary questions','Reviewing an existing plan']),
 ('alternatives','Probate Alternatives','When full probate may not be needed',
  'Not every estate needs full probate. Depending on the facts, Florida law offers shorter routes, such as summary administration, and some property passes straight to a named beneficiary. A conversation can sort out what may apply.',
  ['Summary administration','Property that passes outside probate','Small or older estates','Talking through the options']),
 ('lifetime','Lifetime Documents','Papers that speak for you while you are living',
  'Lifetime documents work during your life rather than after it. They typically include a durable power of attorney for financial matters, a designation of health care surrogate and a living will, so the right person can act if you are unable to.',
  ['Durable power of attorney','Designation of health care surrogate','Living will','Keeping documents current']),
 ('guardian','Guardian Advocacy','Support for an adult with a developmental disability',
  'Guardian advocacy is a Florida court process that lets a family member or other trusted person be appointed to help an adult with a developmental disability make certain decisions, often without a full guardianship.',
  ['Becoming a guardian advocate','Understanding the court process','Questions from parents and caregivers','Next steps after appointment']),
]
GLOSSARY=[
 ('Personal representative','The person a Florida court appoints to handle an estate. Many other states say "executor."'),
 ('Testate / intestate','Testate means a person died with a valid will. Intestate means there was no will, so Florida law decides who inherits.'),
 ('Summary administration','A shorter form of probate Florida allows in certain situations, such as some smaller estates or when the person died more than two years ago.'),
 ('Revocable trust','A trust you can change during your lifetime, often called a living trust. It can let property pass without a full probate case.'),
 ('Health care surrogate','The person you name to make medical decisions for you if you cannot make them yourself.'),
 ('Durable power of attorney','A document that lets someone you choose handle financial and legal matters for you, and keeps working if you become incapacitated.'),
 ('Guardian advocate','A person appointed by a Florida court to help an adult with a developmental disability with certain decisions.'),
 ('Beneficiary','A person or organization named to receive property, for example in a will, a trust or an account form.'),
]
PICKS=[
 ('Someone I love has passed away','probate','Probate'),
 ('We may not need full probate','alternatives','Probate Alternatives'),
 ('I want a will or a trust','wills','Wills & Trusts'),
 ('I want my wishes in writing','planning','Estate Planning'),
 ('Planning in case I can’t decide for myself','lifetime','Lifetime Documents'),
 ('Helping an adult family member with a developmental disability','guardian','Guardian Advocacy'),
]
FAQ=[
 ('Where is the office?',f'The Cobb Law Firm, P.A. is at {STREET}, {CITY}, Florida {ZIP}.'),
 ('Do I need an appointment?','Yes. The firm’s website says consultations are by appointment only, so please call (904) 269-5800 to set a time.'),
 ('What are the office hours?','The firm’s website says office hours vary and that the office is typically available Monday through Thursday, 9 AM to 2 PM. Google lists no hours, so please call to confirm.'),
 ('Can I text the office?','The attorney’s Florida Bar profile lists (904) 269-5800 with “No Text Messages.” Please call.'),
 ('What kinds of matters does the firm handle?','Probate, wills and trusts, estate planning, probate alternatives, lifetime documents and guardian advocacy.'),
 ('Is Mary C. Cobb a member of The Florida Bar?',f'Yes. On {CHECKED}, The Florida Bar’s public member profile (Bar #23972) listed Mary Cottrell Cobb as a member in good standing and eligible to practice law in Florida, admitted 06/16/2006.'),
]
