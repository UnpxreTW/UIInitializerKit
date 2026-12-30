<!-- SPDX-FileCopyrightText: 2026 Unpxre (GitHub: UnpxreTW) -->
<!-- SPDX-License-Identifier: Apache-2.0 -->

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/intro-dark.svg"><img alt="UIInitializerKit. Create and lay out UIKit views in a declarative style. 以宣告式風格建立 UIKit 視圖與佈局。" src="docs/readme/intro-light.svg" width="100%" height="300"></picture>

## Install

Requires iOS 14 or later and Swift 6.0 or later.

```swift
.package(url: "https://github.com/UnpxreTW/UIInitializerKit", branch: "main")
```

The library contains two modules. Import the ones you need.

## Use

```swift
import ConstraintBuilder
import DeclarativeInitialization

let titleLabel = UILabel {
    $0.text = "Hello"
    $0.font = .preferredFont(forTextStyle: .title1)
}

view.addSubview(titleLabel) {
    equal(\.centerXAnchor, to: view)
    equal(\.topAnchor, to: view, \.safeAreaLayoutGuide.topAnchor, constant: 16)
    equal(\.heightAnchor, to: 44)
}
```

The [full guide (in Traditional Chinese)](docs/README.zh-TW.md) lists the supported UIKit types and constraint features.

## Development

UIKit is not available on macOS, so build and test with the iOS Simulator:

```shell
xcodebuild build -scheme UIInitializerKit -destination 'generic/platform=iOS Simulator' -skipPackagePluginValidation
xcodebuild test -scheme UIInitializerKit -destination 'platform=iOS Simulator,name=iPhone 17' -skipPackagePluginValidation
```

## License

[Apache-2.0](LICENSE)
