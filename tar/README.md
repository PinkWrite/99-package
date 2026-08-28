# pw99-tar (tar)

Package name is **pw99-tar**. PinkWrite 99 (PHP + MariaDB)

See [Package Architectures](https://github.com/JesseSteele/Codia/blob/master/Cheat-Sheets/Package-Architectures.md).

Same installer in every tree: `pw99-install`. Destination is `--webroot` (default `/srv/www/pw99`). Interactive does not ask for it. Verb:

```
sudo pw99-install --webroot /srv/www/vapps/pw99.inkisaverb.com --nginx-server-name 99.inkisaverb.com --url https://99.inkisaverb.com
```

Passwordless by default.

## Arch

```console
cd arch
makepkg -s
sudo pacman -U pw99-tar-1.0.0-1-any.pkg.tar.zst
sudo pw99-install
```

## Debian

```console
cd deb/build
dpkg-buildpackage -us -uc
sudo dpkg -i ../pw99-tar_1.0.0-1_all.deb
sudo pw99-install
```

## RPM

```console
cd rpm
rpmbuild --define "_topdir $PWD/rpmbuild" -ba rpmbuild/SPECS/pw99-tar.spec
sudo rpm -Uvh rpmbuild/RPMS/noarch/pw99-tar-1.0.0-1.noarch.rpm
sudo pw99-install
```

Live config: `/etc/pw99/config`. Sample ships in `/usr/share/pw99/`. Crypto wallets: `/etc/pw99/wallet` (mode 0700).
