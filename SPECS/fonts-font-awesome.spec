%define _fontsdir %{_datadir}/fonts

%global fontname fontawesome
%global fontconf 60-%{fontname}.conf

Name:           fonts-font-awesome
Version:        4.7.0
Release:        1%{?dist}
Summary:        Iconic font set, web assets
Summary(ru):    Набор иконок-шрифтов, web-файлы
License:        OFL-1.1 AND MIT
URL:            https://fontawesome.com/v4/
# RU: ВАЖНО: берём именно tag v4.7.0, чтобы были css/fonts/less/scss.
# EN: IMPORTANT: use tag v4.7.0 to ensure css/fonts/less/scss are present.
Source0:        https://github.com/FortAwesome/Font-Awesome/archive/refs/tags/v%{version}.tar.gz
Source1:        fontawesome-fonts-fontconfig.conf
Source2:        README-Trademarks.txt

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

Provides:       fonts-ttf-fontawesome-web = %{version}-%{release}
Obsoletes:      fonts-ttf-fontawesome-web < %{version}-%{release}

%description
Font Awesome provides scalable vector icons that can be customized in size,
color, shadow, and other CSS-driven properties. This package contains web
assets: CSS/SCSS/LESS and web font formats (WOFF/WOFF2/EOT/SVG).

%description -l ru
Font Awesome предоставляет масштабируемые векторные иконки, которые можно
настраивать по размеру, цвету, тени и другим свойствам через CSS. Этот пакет
содержит web-ресурсы: CSS/SCSS/LESS и web-форматы шрифтов (WOFF/WOFF2/EOT/SVG).

%package        -n fonts-otf-fontawesome
Summary:        Iconic font set
Summary(ru):    Набор иконок-шрифтов
License:        OFL-1.1

Provides:       fonts-ttf-fontawesome = %{version}-%{release}
Obsoletes:      fonts-ttf-fontawesome < %{version}-%{release}

Requires(post):   fontconfig
Requires(postun): fontconfig

%description -n fonts-otf-fontawesome
Font Awesome provides scalable vector icons. This subpackage contains OpenType
font files intended for local installation.

%description -l ru -n fonts-otf-fontawesome
Font Awesome предоставляет масштабируемые векторные иконки. Этот подпакет
содержит файлы шрифтов OpenType для локальной установки.

%prep
# RU: GitHub-архив распаковывается в Font-Awesome-%{version}.
# EN: GitHub archive extracts into Font-Awesome-%{version}.
%setup -q -n Font-Awesome-%{version}
cp -p %{SOURCE2} .

%build
# RU: Нечего собирать.
# EN: Nothing to build.

%install
# RU: Web-ассеты: CSS/LESS/SCSS + web fonts.
# EN: Web assets: CSS/LESS/SCSS + web fonts.
# RU: В v4.7.0 каталоги называются именно так: css/ less/ scss/ fonts/
# EN: In v4.7.0 directories are named exactly: css/ less/ scss/ fonts/
install -d %{buildroot}%{_datadir}/%{name}/{fonts,css,less,scss}
install -m 0644 css/*   %{buildroot}%{_datadir}/%{name}/css/
install -m 0644 scss/*  %{buildroot}%{_datadir}/%{name}/scss/
install -m 0644 less/*  %{buildroot}%{_datadir}/%{name}/less/
install -m 0644 fonts/* %{buildroot}%{_datadir}/%{name}/fonts/

# RU: Системная установка .otf (для fontconfig/локального использования).
# EN: System install of .otf (for fontconfig/local use).
install -d %{buildroot}%{_fontsdir}/otf/%{fontname}/
if [ -f %{buildroot}%{_datadir}/%{name}/fonts/FontAwesome.otf ]; then
    mv %{buildroot}%{_datadir}/%{name}/fonts/FontAwesome.otf %{buildroot}%{_fontsdir}/otf/%{fontname}/
    ln -s %{_fontsdir}/otf/%{fontname}/FontAwesome.otf %{buildroot}%{_datadir}/%{name}/fonts/FontAwesome.otf
fi

# RU: Fontconfig-конфиг (если нужен алиас/настройка семейства).
# EN: Fontconfig config (for aliases/family tuning if needed).
install -d %{buildroot}%{_datadir}/fontconfig/conf.avail
install -m 0644 %{SOURCE1} %{buildroot}%{_datadir}/fontconfig/conf.avail/%{fontconf}

install -d %{buildroot}%{_sysconfdir}/fonts/conf.d
ln -s %{_datadir}/fontconfig/conf.avail/%{fontconf} %{buildroot}%{_sysconfdir}/fonts/conf.d/%{fontconf}

%post -n fonts-otf-fontawesome
/usr/bin/fc-cache -s >/dev/null 2>&1 || :

%postun -n fonts-otf-fontawesome
/usr/bin/fc-cache -s >/dev/null 2>&1 || :

%files
%doc README-Trademarks.txt
%{_datadir}/%{name}
# RU: Не кладём OTF в основной пакет (он в подпакете).
# EN: Do not ship OTF in the main package (it is in the subpackage).
%exclude %{_datadir}/%{name}/fonts/FontAwesome.otf

%files -n fonts-otf-fontawesome
%{_fontsdir}/otf/%{fontname}/FontAwesome.otf
%{_datadir}/fontconfig/conf.avail/%{fontconf}
%config(noreplace) %{_sysconfdir}/fonts/conf.d/%{fontconf}
# RU: Symlink обратно в web-каталог.
# EN: Symlink back into the web asset directory.
%{_datadir}/%{name}/fonts/FontAwesome.otf

%changelog
* Tue Jan 20 2026 NiceOS Team <niceos@ncsgp.ru> - 4.7.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
