Name:           python3-passlib
Version:        1.7.4
Release:        1%{?dist}
Summary:        Universal password hashing library for Python
Summary(ru):    Универсальная библиотека для безопасного хеширования паролей на Python
License:        BSD-3-Clause AND Beerware AND UnixCrypt AND ISC
URL:            https://foss.heptapod.net/python-libs/passlib
BuildArch:      noarch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

Source0:        https://foss.heptapod.net/python-libs/passlib/-/archive/1.7.4/passlib-1.7.4.tar.bz2

%description
Passlib is a powerful and flexible Python library for secure password hashing. It supports more than
20 hashing schemes, including bcrypt, PBKDF2, and scrypt. Passlib provides a convenient API for
creating password hashes, verifying passwords, and upgrading stored hashes as security requirements
change. It is useful both for application developers and for tools interacting with system password
databases such as /etc/shadow.

%description -l ru
Passlib — мощная и гибкая библиотека Python для безопасного хеширования паролей. Она поддерживает
более 20 алгоритмов, включая bcrypt, PBKDF2 и scrypt. Passlib предоставляет удобный интерфейс для
создания хеша, проверки пароля и постепенного обновления хешей при смене требований безопасности.
Библиотека полезна как разработчикам приложений, так и инструментам, работающим с системными файлами
паролей (например, /etc/shadow).

%prep
%autosetup -n passlib-%{version}

# RU: Удаляем проблемный блок keywords из setup.py до исправления upstream.
# EN: Drop problematic 'keywords' block from setup.py until upstream fixes it.
sed -i '/keywords="""/,/"""/d' setup.py

%build
# RU: Фиксируем время сборки для воспроизводимости (как в исходном spec).
# EN: Fix build time for reproducibility (as in the original spec).
export SOURCE_DATE_EPOCH=$(date -d '2025-04-12 00:00:00Z' +%s)

# RU: Отключаем post-tag и фиксируем версию для PEP517 (как в исходном spec).
# EN: Disable post-tag and pin version for PEP517 (as in the original spec).
export PASSLIB_SETUP_TAG_RELEASE="no"
export SETUPTOOLS_SCM_PRETEND_VERSION="1.7.4"
export SETUPTOOLS_SCM_PRETEND_VERSION_FOR_PYPROJECT="1.7.4"

%pyproject_wheel

%install
export PASSLIB_SETUP_TAG_RELEASE="no"
%pyproject_install

%check
# RU: Пропускаем нестабильный тест (как в исходном spec).
# EN: Skip an unstable test (as in the original spec).
%pytest -k 'not test_82_crypt_support'

%files
%defattr(-,root,root,-)
%license LICENSE
%doc README
%{python3_sitelib}/*
%{python3_sitearch}/*

%changelog
* Sun Jan 11 2026 NiceOS Team <niceos@ncsgp.ru> - 1.7.4-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
