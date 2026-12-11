from flask_sqlalchemy import SQLAlchemy
from flask_admin import Admin

db = SQLAlchemy()

admin = Admin()


# Association table for the many-to-many relationship between Bands and Albums.
# Each row says "this band contributed to this album". An album with more than
# one row here is a collaboration between multiple bands.
band_albums = db.Table(
    'band_albums',
    db.Column('BandID', db.Integer, db.ForeignKey(
        'bands.BandID'), primary_key=True),
    db.Column('AlbumID', db.Integer, db.ForeignKey(
        'albums.AlbumID'), primary_key=True)
)


class Bands(db.Model):
    BandID = db.Column(db.Integer, primary_key=True)
    BandName = db.Column(db.String(80), nullable=False)
    FormedYear = db.Column(db.Integer)
    HomeLocation = db.Column(db.String(80))
    # Removed members relationship in favor of memberships
    # members = db.relationship('Members', backref='band', lazy=True)
    memberships = db.relationship('Memberships', backref='band', lazy=True)
    # Albums is now many-to-many through the band_albums table.
    # The 'bands' backref gives each album a list of all contributing bands.
    albums = db.relationship('Albums', secondary=band_albums,
                             backref=db.backref('bands', lazy=True), lazy=True)


class Members(db.Model):
    MemberID = db.Column(db.Integer, primary_key=True)
    # Removed BandID
    # BandID = db.Column(db.Integer, db.ForeignKey(
    #     'band.BandID'), nullable=False)
    MemberName = db.Column(db.String(80), nullable=False)
    MainPosition = db.Column(db.String(80))
    # Add relationship to memberships table
    memberships = db.relationship('Memberships', backref='member', lazy=True)


class Memberships(db.Model):
    MembershipID = db.Column(db.Integer, primary_key=True)
    BandID = db.Column(db.Integer, db.ForeignKey(
        'bands.BandID'), nullable=False)
    MemberID = db.Column(db.Integer, db.ForeignKey(
        'members.MemberID'), nullable=False)
    Role = db.Column(db.String(80))
    StartYear = db.Column(db.Integer)
    EndYear = db.Column(db.Integer)


class Albums(db.Model):
    AlbumID = db.Column(db.Integer, primary_key=True)
    # Removed BandID in favor of the band_albums association table
    # BandID = db.Column(db.Integer, db.ForeignKey(
    #     'bands.BandID'), nullable=False)
    AlbumTitle = db.Column(db.String(80), nullable=False)
    ReleaseYear = db.Column(db.Integer)
