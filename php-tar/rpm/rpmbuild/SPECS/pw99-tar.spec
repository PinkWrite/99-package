Name:           pw99-tar
Version:        1.0.0
Release:        1%{?dist}
Summary:        PinkWrite 99 (PHP + MariaDB)
License:        GPL-3.0-or-later
URL:            https://github.com/PinkWrite/99
BuildArch:      noarch
BuildRequires:  wget
Requires:       php php-mysqlnd nginx mariadb
Conflicts:      pw99 pw99-git pw99-tar
Obsoletes:      pw99 pw99-git pw99-tar
Source1:        pw99-install
Source2:        pw99.conf


%description
Writing classroom CMS. PHP 8 and MariaDB, same class of host as WordPress.

%prep
true

%build
rm -rf src-app app.tar.gz
wget -O app.tar.gz "https://github.com/PinkWrite/99/archive/refs/heads/master.tar.gz"
tar xf app.tar.gz
mv 99-master src-app
rm -f app.tar.gz
true

%install
install -d %{buildroot}/usr/share/pw99 %{buildroot}/etc/pw99 %{buildroot}/srv/www/pw99 %{buildroot}/usr/share/pw99/nginx
cp -a src-app/. %{buildroot}/usr/share/pw99/
rm -f %{buildroot}/usr/share/pw99/pw99-config.php
install -Dm755 %{_sourcedir}/pw99-install %{buildroot}/usr/share/pw99/pw99-install
install -Dm644 %{_sourcedir}/pw99.conf %{buildroot}/usr/share/pw99/nginx/pw99.conf

%files
/usr/share/pw99
%dir /etc/pw99
%dir /srv/www/pw99


%post
echo "Run /usr/share/pw99/pw99-install (passwordless by default)"
