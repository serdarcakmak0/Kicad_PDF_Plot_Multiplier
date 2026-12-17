# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'form.ui'
##
## Created by: Qt User Interface Compiler version 6.12.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QCheckBox, QComboBox, QDoubleSpinBox,
    QFormLayout, QFrame, QGroupBox, QHBoxLayout,
    QLabel, QMainWindow, QMenuBar, QPushButton,
    QSizePolicy, QSpacerItem, QSpinBox, QStatusBar,
    QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1180, 800)
        MainWindow.setMinimumSize(QSize(980, 720))
        MainWindow.setAcceptDrops(True)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.mainHorizontalLayout = QHBoxLayout(self.centralwidget)
        self.mainHorizontalLayout.setSpacing(14)
        self.mainHorizontalLayout.setObjectName(u"mainHorizontalLayout")
        self.mainHorizontalLayout.setContentsMargins(12, 6, 12, 6)
        self.leftPanel = QWidget(self.centralwidget)
        self.leftPanel.setObjectName(u"leftPanel")
        self.leftPanel.setMinimumSize(QSize(408, 0))
        self.leftPanel.setMaximumSize(QSize(445, 16777215))
        self.leftPanelLayout = QVBoxLayout(self.leftPanel)
        self.leftPanelLayout.setSpacing(4)
        self.leftPanelLayout.setObjectName(u"leftPanelLayout")
        self.leftPanelLayout.setContentsMargins(0, 0, 0, 0)
        self.langBarLayout = QHBoxLayout()
        self.langBarLayout.setSpacing(8)
        self.langBarLayout.setObjectName(u"langBarLayout")
        self.langBarLayout.setContentsMargins(4, 0, 2, 0)
        self.lblLanguage = QLabel(self.leftPanel)
        self.lblLanguage.setObjectName(u"lblLanguage")

        self.langBarLayout.addWidget(self.lblLanguage)

        self.langHorizontalSpacer = QSpacerItem(20, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.langBarLayout.addItem(self.langHorizontalSpacer)

        self.comboLanguage = QComboBox(self.leftPanel)
        self.comboLanguage.addItem("")
        self.comboLanguage.addItem("")
        self.comboLanguage.setObjectName(u"comboLanguage")
        self.comboLanguage.setMinimumSize(QSize(155, 26))

        self.langBarLayout.addWidget(self.comboLanguage)


        self.leftPanelLayout.addLayout(self.langBarLayout)

        self.grpSource = QGroupBox(self.leftPanel)
        self.grpSource.setObjectName(u"grpSource")
        self.sourceLayout = QVBoxLayout(self.grpSource)
        self.sourceLayout.setSpacing(5)
        self.sourceLayout.setObjectName(u"sourceLayout")
        self.sourceLayout.setContentsMargins(8, 5, 8, 5)
        self.dropZoneFrame = QFrame(self.grpSource)
        self.dropZoneFrame.setObjectName(u"dropZoneFrame")
        self.dropZoneFrame.setMinimumSize(QSize(0, 42))
        self.dropZoneFrame.setFrameShape(QFrame.StyledPanel)
        self.dropZoneFrame.setFrameShadow(QFrame.Raised)
        self.dropZoneLayout = QVBoxLayout(self.dropZoneFrame)
        self.dropZoneLayout.setObjectName(u"dropZoneLayout")
        self.dropZoneLayout.setContentsMargins(6, 3, 6, 3)
        self.lblFileName = QLabel(self.dropZoneFrame)
        self.lblFileName.setObjectName(u"lblFileName")
        self.lblFileName.setAlignment(Qt.AlignCenter)
        self.lblFileName.setWordWrap(True)

        self.dropZoneLayout.addWidget(self.lblFileName)


        self.sourceLayout.addWidget(self.dropZoneFrame)

        self.btnSelectFile = QPushButton(self.grpSource)
        self.btnSelectFile.setObjectName(u"btnSelectFile")
        self.btnSelectFile.setMinimumSize(QSize(0, 26))

        self.sourceLayout.addWidget(self.btnSelectFile)


        self.leftPanelLayout.addWidget(self.grpSource)

        self.grpCrop = QGroupBox(self.leftPanel)
        self.grpCrop.setObjectName(u"grpCrop")
        self.cropLayout = QVBoxLayout(self.grpCrop)
        self.cropLayout.setSpacing(4)
        self.cropLayout.setObjectName(u"cropLayout")
        self.cropLayout.setContentsMargins(8, 5, 8, 5)
        self.chkAutoCrop = QCheckBox(self.grpCrop)
        self.chkAutoCrop.setObjectName(u"chkAutoCrop")
        self.chkAutoCrop.setChecked(True)

        self.cropLayout.addWidget(self.chkAutoCrop)

        self.formCropLayout = QFormLayout()
        self.formCropLayout.setObjectName(u"formCropLayout")
        self.formCropLayout.setHorizontalSpacing(10)
        self.formCropLayout.setVerticalSpacing(4)
        self.lblCropPadTitle = QLabel(self.grpCrop)
        self.lblCropPadTitle.setObjectName(u"lblCropPadTitle")

        self.formCropLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.lblCropPadTitle)

        self.spinCropPadding = QDoubleSpinBox(self.grpCrop)
        self.spinCropPadding.setObjectName(u"spinCropPadding")
        self.spinCropPadding.setMinimumSize(QSize(0, 26))
        self.spinCropPadding.setDecimals(1)
        self.spinCropPadding.setMinimum(0.000000000000000)
        self.spinCropPadding.setMaximum(25.000000000000000)
        self.spinCropPadding.setSingleStep(0.500000000000000)
        self.spinCropPadding.setValue(0.500000000000000)

        self.formCropLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.spinCropPadding)


        self.cropLayout.addLayout(self.formCropLayout)

        self.lblCircuitSize = QLabel(self.grpCrop)
        self.lblCircuitSize.setObjectName(u"lblCircuitSize")
        self.lblCircuitSize.setWordWrap(True)

        self.cropLayout.addWidget(self.lblCircuitSize)


        self.leftPanelLayout.addWidget(self.grpCrop)

        self.grpGrid = QGroupBox(self.leftPanel)
        self.grpGrid.setObjectName(u"grpGrid")
        self.gridGroupLayout = QVBoxLayout(self.grpGrid)
        self.gridGroupLayout.setSpacing(5)
        self.gridGroupLayout.setObjectName(u"gridGroupLayout")
        self.gridGroupLayout.setContentsMargins(8, 5, 8, 5)
        self.formOrientationAndRotation = QFormLayout()
        self.formOrientationAndRotation.setObjectName(u"formOrientationAndRotation")
        self.formOrientationAndRotation.setFieldGrowthPolicy(QFormLayout.AllNonFixedFieldsGrow)
        self.formOrientationAndRotation.setHorizontalSpacing(10)
        self.formOrientationAndRotation.setVerticalSpacing(4)
        self.lblOrientationTitle = QLabel(self.grpGrid)
        self.lblOrientationTitle.setObjectName(u"lblOrientationTitle")

        self.formOrientationAndRotation.setWidget(0, QFormLayout.ItemRole.LabelRole, self.lblOrientationTitle)

        self.comboOrientation = QComboBox(self.grpGrid)
        self.comboOrientation.addItem("")
        self.comboOrientation.addItem("")
        self.comboOrientation.setObjectName(u"comboOrientation")
        self.comboOrientation.setMinimumSize(QSize(0, 26))

        self.formOrientationAndRotation.setWidget(0, QFormLayout.ItemRole.FieldRole, self.comboOrientation)

        self.lblCircuitRotationTitle = QLabel(self.grpGrid)
        self.lblCircuitRotationTitle.setObjectName(u"lblCircuitRotationTitle")

        self.formOrientationAndRotation.setWidget(1, QFormLayout.ItemRole.LabelRole, self.lblCircuitRotationTitle)

        self.comboCircuitRotation = QComboBox(self.grpGrid)
        self.comboCircuitRotation.addItem("")
        self.comboCircuitRotation.addItem("")
        self.comboCircuitRotation.addItem("")
        self.comboCircuitRotation.addItem("")
        self.comboCircuitRotation.setObjectName(u"comboCircuitRotation")
        self.comboCircuitRotation.setMinimumSize(QSize(0, 26))

        self.formOrientationAndRotation.setWidget(1, QFormLayout.ItemRole.FieldRole, self.comboCircuitRotation)


        self.gridGroupLayout.addLayout(self.formOrientationAndRotation)

        self.btnRotate90 = QPushButton(self.grpGrid)
        self.btnRotate90.setObjectName(u"btnRotate90")
        self.btnRotate90.setMinimumSize(QSize(0, 26))

        self.gridGroupLayout.addWidget(self.btnRotate90)

        self.rowGridCountsLayout = QHBoxLayout()
        self.rowGridCountsLayout.setSpacing(8)
        self.rowGridCountsLayout.setObjectName(u"rowGridCountsLayout")
        self.lblColsTitle = QLabel(self.grpGrid)
        self.lblColsTitle.setObjectName(u"lblColsTitle")

        self.rowGridCountsLayout.addWidget(self.lblColsTitle)

        self.spinCols = QSpinBox(self.grpGrid)
        self.spinCols.setObjectName(u"spinCols")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(1)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.spinCols.sizePolicy().hasHeightForWidth())
        self.spinCols.setSizePolicy(sizePolicy)
        self.spinCols.setMinimumSize(QSize(0, 26))
        self.spinCols.setMinimum(1)
        self.spinCols.setMaximum(40)
        self.spinCols.setValue(2)

        self.rowGridCountsLayout.addWidget(self.spinCols)

        self.lblRowsTitle = QLabel(self.grpGrid)
        self.lblRowsTitle.setObjectName(u"lblRowsTitle")

        self.rowGridCountsLayout.addWidget(self.lblRowsTitle)

        self.spinRows = QSpinBox(self.grpGrid)
        self.spinRows.setObjectName(u"spinRows")
        sizePolicy.setHeightForWidth(self.spinRows.sizePolicy().hasHeightForWidth())
        self.spinRows.setSizePolicy(sizePolicy)
        self.spinRows.setMinimumSize(QSize(0, 26))
        self.spinRows.setMinimum(1)
        self.spinRows.setMaximum(40)
        self.spinRows.setValue(3)

        self.rowGridCountsLayout.addWidget(self.spinRows)


        self.gridGroupLayout.addLayout(self.rowGridCountsLayout)

        self.btnAutoFit = QPushButton(self.grpGrid)
        self.btnAutoFit.setObjectName(u"btnAutoFit")
        self.btnAutoFit.setMinimumSize(QSize(0, 26))

        self.gridGroupLayout.addWidget(self.btnAutoFit)

        self.formGridSpacing = QFormLayout()
        self.formGridSpacing.setObjectName(u"formGridSpacing")
        self.formGridSpacing.setFieldGrowthPolicy(QFormLayout.AllNonFixedFieldsGrow)
        self.formGridSpacing.setHorizontalSpacing(10)
        self.formGridSpacing.setVerticalSpacing(4)
        self.lblMarginTitle = QLabel(self.grpGrid)
        self.lblMarginTitle.setObjectName(u"lblMarginTitle")

        self.formGridSpacing.setWidget(0, QFormLayout.ItemRole.LabelRole, self.lblMarginTitle)

        self.spinMargin = QDoubleSpinBox(self.grpGrid)
        self.spinMargin.setObjectName(u"spinMargin")
        self.spinMargin.setMinimumSize(QSize(0, 26))
        self.spinMargin.setDecimals(1)
        self.spinMargin.setMinimum(0.000000000000000)
        self.spinMargin.setMaximum(60.000000000000000)
        self.spinMargin.setSingleStep(1.000000000000000)
        self.spinMargin.setValue(10.000000000000000)

        self.formGridSpacing.setWidget(0, QFormLayout.ItemRole.FieldRole, self.spinMargin)


        self.gridGroupLayout.addLayout(self.formGridSpacing)

        self.rowGapsLayout = QHBoxLayout()
        self.rowGapsLayout.setSpacing(8)
        self.rowGapsLayout.setObjectName(u"rowGapsLayout")
        self.lblGapXTitle = QLabel(self.grpGrid)
        self.lblGapXTitle.setObjectName(u"lblGapXTitle")

        self.rowGapsLayout.addWidget(self.lblGapXTitle)

        self.spinGapX = QDoubleSpinBox(self.grpGrid)
        self.spinGapX.setObjectName(u"spinGapX")
        sizePolicy.setHeightForWidth(self.spinGapX.sizePolicy().hasHeightForWidth())
        self.spinGapX.setSizePolicy(sizePolicy)
        self.spinGapX.setMinimumSize(QSize(0, 26))
        self.spinGapX.setDecimals(1)
        self.spinGapX.setMinimum(0.000000000000000)
        self.spinGapX.setMaximum(60.000000000000000)
        self.spinGapX.setSingleStep(1.000000000000000)
        self.spinGapX.setValue(5.000000000000000)

        self.rowGapsLayout.addWidget(self.spinGapX)

        self.lblGapYTitle = QLabel(self.grpGrid)
        self.lblGapYTitle.setObjectName(u"lblGapYTitle")

        self.rowGapsLayout.addWidget(self.lblGapYTitle)

        self.spinGapY = QDoubleSpinBox(self.grpGrid)
        self.spinGapY.setObjectName(u"spinGapY")
        sizePolicy.setHeightForWidth(self.spinGapY.sizePolicy().hasHeightForWidth())
        self.spinGapY.setSizePolicy(sizePolicy)
        self.spinGapY.setMinimumSize(QSize(0, 26))
        self.spinGapY.setDecimals(1)
        self.spinGapY.setMinimum(0.000000000000000)
        self.spinGapY.setMaximum(60.000000000000000)
        self.spinGapY.setSingleStep(1.000000000000000)
        self.spinGapY.setValue(5.000000000000000)

        self.rowGapsLayout.addWidget(self.spinGapY)


        self.gridGroupLayout.addLayout(self.rowGapsLayout)

        self.chkCenterOnPage = QCheckBox(self.grpGrid)
        self.chkCenterOnPage.setObjectName(u"chkCenterOnPage")
        self.chkCenterOnPage.setChecked(True)

        self.gridGroupLayout.addWidget(self.chkCenterOnPage)


        self.leftPanelLayout.addWidget(self.grpGrid)

        self.grpOptions = QGroupBox(self.leftPanel)
        self.grpOptions.setObjectName(u"grpOptions")
        self.optionsLayout = QVBoxLayout(self.grpOptions)
        self.optionsLayout.setSpacing(4)
        self.optionsLayout.setObjectName(u"optionsLayout")
        self.optionsLayout.setContentsMargins(8, 5, 8, 5)
        self.chkMirror = QCheckBox(self.grpOptions)
        self.chkMirror.setObjectName(u"chkMirror")

        self.optionsLayout.addWidget(self.chkMirror)

        self.chkCutMarks = QCheckBox(self.grpOptions)
        self.chkCutMarks.setObjectName(u"chkCutMarks")
        self.chkCutMarks.setChecked(False)

        self.optionsLayout.addWidget(self.chkCutMarks)

        self.chkLavaAnim = QCheckBox(self.grpOptions)
        self.chkLavaAnim.setObjectName(u"chkLavaAnim")
        self.chkLavaAnim.setChecked(True)

        self.optionsLayout.addWidget(self.chkLavaAnim)


        self.leftPanelLayout.addWidget(self.grpOptions)

        self.verticalSpacer = QSpacerItem(20, 4, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.leftPanelLayout.addItem(self.verticalSpacer)

        self.lblStatusSummary = QLabel(self.leftPanel)
        self.lblStatusSummary.setObjectName(u"lblStatusSummary")
        self.lblStatusSummary.setAlignment(Qt.AlignCenter)
        self.lblStatusSummary.setWordWrap(True)

        self.leftPanelLayout.addWidget(self.lblStatusSummary)

        self.btnExportPdf = QPushButton(self.leftPanel)
        self.btnExportPdf.setObjectName(u"btnExportPdf")
        self.btnExportPdf.setEnabled(False)
        self.btnExportPdf.setMinimumSize(QSize(0, 36))

        self.leftPanelLayout.addWidget(self.btnExportPdf)


        self.mainHorizontalLayout.addWidget(self.leftPanel)

        self.grpPreview = QGroupBox(self.centralwidget)
        self.grpPreview.setObjectName(u"grpPreview")
        self.previewGroupLayout = QVBoxLayout(self.grpPreview)
        self.previewGroupLayout.setSpacing(6)
        self.previewGroupLayout.setObjectName(u"previewGroupLayout")
        self.previewContainer = QFrame(self.grpPreview)
        self.previewContainer.setObjectName(u"previewContainer")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy1.setHorizontalStretch(1)
        sizePolicy1.setVerticalStretch(1)
        sizePolicy1.setHeightForWidth(self.previewContainer.sizePolicy().hasHeightForWidth())
        self.previewContainer.setSizePolicy(sizePolicy1)
        self.previewContainer.setFrameShape(QFrame.NoFrame)
        self.previewContainer.setFrameShadow(QFrame.Plain)
        self.previewContainerLayout = QVBoxLayout(self.previewContainer)
        self.previewContainerLayout.setSpacing(0)
        self.previewContainerLayout.setObjectName(u"previewContainerLayout")
        self.previewContainerLayout.setContentsMargins(0, 0, 0, 0)

        self.previewGroupLayout.addWidget(self.previewContainer)

        self.lblPreviewHint = QLabel(self.grpPreview)
        self.lblPreviewHint.setObjectName(u"lblPreviewHint")
        self.lblPreviewHint.setAlignment(Qt.AlignCenter)

        self.previewGroupLayout.addWidget(self.lblPreviewHint)


        self.mainHorizontalLayout.addWidget(self.grpPreview)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 1180, 22))
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"KiCad PCB PDF Multiplier \u2014 Toner Transfer Layout Tool", None))
        self.lblLanguage.setText(QCoreApplication.translate("MainWindow", u"\U0001f310 Language:", None))
        self.comboLanguage.setItemText(0, QCoreApplication.translate("MainWindow", u"\U0001f1ec\U0001f1e7 English", None))
        self.comboLanguage.setItemText(1, QCoreApplication.translate("MainWindow", u"\U0001f1f9\U0001f1f7 T\U000000fcrk\U000000e7e", None))

        self.grpSource.setTitle(QCoreApplication.translate("MainWindow", u"1. Source PCB File", None))
        self.lblFileName.setText(QCoreApplication.translate("MainWindow", u"Drag & drop a KiCad PCB PDF here\n"
"or select a file below", None))
        self.btnSelectFile.setText(QCoreApplication.translate("MainWindow", u"Select PDF File...", None))
        self.grpCrop.setTitle(QCoreApplication.translate("MainWindow", u"2. Auto Circuit Detection (Auto-Crop)", None))
        self.chkAutoCrop.setText(QCoreApplication.translate("MainWindow", u"Auto-Detect && Crop Circuit Area", None))
        self.lblCropPadTitle.setText(QCoreApplication.translate("MainWindow", u"Crop Padding:", None))
        self.spinCropPadding.setSuffix(QCoreApplication.translate("MainWindow", u" mm", None))
        self.lblCircuitSize.setText(QCoreApplication.translate("MainWindow", u"Detected Size: -", None))
        self.grpGrid.setTitle(QCoreApplication.translate("MainWindow", u"3. Paper && Grid Layout", None))
        self.lblOrientationTitle.setText(QCoreApplication.translate("MainWindow", u"Paper Orientation:", None))
        self.comboOrientation.setItemText(0, QCoreApplication.translate("MainWindow", u"A4 Portrait (210 \u00d7 297 mm)", None))
        self.comboOrientation.setItemText(1, QCoreApplication.translate("MainWindow", u"A4 Landscape (297 \u00d7 210 mm)", None))

        self.lblCircuitRotationTitle.setText(QCoreApplication.translate("MainWindow", u"Circuit Rotation:", None))
        self.comboCircuitRotation.setItemText(0, QCoreApplication.translate("MainWindow", u"0\u00b0 (Original)", None))
        self.comboCircuitRotation.setItemText(1, QCoreApplication.translate("MainWindow", u"Rotate 90\u00b0", None))
        self.comboCircuitRotation.setItemText(2, QCoreApplication.translate("MainWindow", u"Rotate 180\u00b0", None))
        self.comboCircuitRotation.setItemText(3, QCoreApplication.translate("MainWindow", u"Rotate 270\u00b0", None))

#if QT_CONFIG(tooltip)
        self.btnRotate90.setToolTip(QCoreApplication.translate("MainWindow", u"Rotates the circuit by +90\u00b0 on each click (0\u00b0 \u2192 90\u00b0 \u2192 180\u00b0 \u2192 270\u00b0)", None))
#endif // QT_CONFIG(tooltip)
        self.btnRotate90.setText(QCoreApplication.translate("MainWindow", u"\u21bb Rotate Circuit 90\u00b0", None))
        self.lblColsTitle.setText(QCoreApplication.translate("MainWindow", u"Cols (X):", None))
        self.lblRowsTitle.setText(QCoreApplication.translate("MainWindow", u"Rows (Y):", None))
        self.btnAutoFit.setText(QCoreApplication.translate("MainWindow", u"Auto-Fit Maximum Copies", None))
        self.lblMarginTitle.setText(QCoreApplication.translate("MainWindow", u"Page Margin:", None))
        self.spinMargin.setSuffix(QCoreApplication.translate("MainWindow", u" mm", None))
        self.lblGapXTitle.setText(QCoreApplication.translate("MainWindow", u"Gap X:", None))
        self.spinGapX.setSuffix(QCoreApplication.translate("MainWindow", u" mm", None))
        self.lblGapYTitle.setText(QCoreApplication.translate("MainWindow", u"Gap Y:", None))
        self.spinGapY.setSuffix(QCoreApplication.translate("MainWindow", u" mm", None))
#if QT_CONFIG(tooltip)
        self.chkCenterOnPage.setToolTip(QCoreApplication.translate("MainWindow", u"When unchecked, tiles align to top-left so unused bottom paper can be trimmed and reused.", None))
#endif // QT_CONFIG(tooltip)
        self.chkCenterOnPage.setText(QCoreApplication.translate("MainWindow", u"Center Grid on Page", None))
        self.grpOptions.setTitle(QCoreApplication.translate("MainWindow", u"4. Toner Transfer Options", None))
        self.chkMirror.setText(QCoreApplication.translate("MainWindow", u"Mirror Horizontally", None))
        self.chkCutMarks.setText(QCoreApplication.translate("MainWindow", u"Add Cut Guide Lines", None))
        self.chkLavaAnim.setText(QCoreApplication.translate("MainWindow", u"\u2728 Neon Lava Background Animation", None))
        self.lblStatusSummary.setText(QCoreApplication.translate("MainWindow", u"Load a PCB PDF file to begin", None))
        self.btnExportPdf.setText(QCoreApplication.translate("MainWindow", u"Export Tiled A4 PDF...", None))
        self.grpPreview.setTitle(QCoreApplication.translate("MainWindow", u"A4 Output Preview (Strict 100% 1:1 Scale)", None))
        self.lblPreviewHint.setText(QCoreApplication.translate("MainWindow", u"Tip: Drag & drop a PDF anywhere in the window. Physical 1:1 PCB scale is strictly preserved.", None))
    # retranslateUi

