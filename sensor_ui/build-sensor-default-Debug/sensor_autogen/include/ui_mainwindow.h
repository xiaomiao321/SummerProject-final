/********************************************************************************
** Form generated from reading UI file 'mainwindow.ui'
**
** Created by: Qt User Interface Compiler version 6.5.3
**
** WARNING! All changes made in this file will be lost when recompiling UI file!
********************************************************************************/

#ifndef UI_MAINWINDOW_H
#define UI_MAINWINDOW_H

#include <QtCore/QVariant>
#include <QtWidgets/QApplication>
#include <QtWidgets/QDoubleSpinBox>
#include <QtWidgets/QGridLayout>
#include <QtWidgets/QLabel>
#include <QtWidgets/QMainWindow>
#include <QtWidgets/QMenuBar>
#include <QtWidgets/QStatusBar>
#include <QtWidgets/QWidget>

QT_BEGIN_NAMESPACE

class Ui_MainWindow
{
public:
    QWidget *centralwidget;
    QWidget *O2Widget;
    QGridLayout *gridLayout;
    QWidget *CO2Widget;
    QLabel *label_2;
    QDoubleSpinBox *doubleSpinBox_4;
    QLabel *label_14;
    QDoubleSpinBox *doubleSpinBox_3;
    QLabel *label_13;
    QWidget *CH4Widget;
    QLabel *label_3;
    QDoubleSpinBox *doubleSpinBox_6;
    QLabel *label_15;
    QLabel *label_16;
    QDoubleSpinBox *doubleSpinBox_5;
    QWidget *H2Widget;
    QLabel *label_8;
    QDoubleSpinBox *doubleSpinBox_8;
    QLabel *label_18;
    QLabel *label_17;
    QDoubleSpinBox *doubleSpinBox_7;
    QWidget *C2H4Widget;
    QLabel *label_10;
    QDoubleSpinBox *doubleSpinBox_10;
    QDoubleSpinBox *doubleSpinBox_9;
    QLabel *label_19;
    QLabel *label_20;
    QWidget *CH4OWidget;
    QLabel *label_11;
    QDoubleSpinBox *doubleSpinBox_12;
    QLabel *label_21;
    QLabel *label_22;
    QDoubleSpinBox *doubleSpinBox_11;
    QWidget *O2Widget_2;
    QLabel *label_5;
    QDoubleSpinBox *doubleSpinBox;
    QLabel *label_7;
    QLabel *label_12;
    QDoubleSpinBox *doubleSpinBox_2;
    QWidget *widget;
    QLabel *label;
    QLabel *label_6;
    QMenuBar *menubar;
    QStatusBar *statusbar;

    void setupUi(QMainWindow *MainWindow)
    {
        if (MainWindow->objectName().isEmpty())
            MainWindow->setObjectName("MainWindow");
        MainWindow->resize(800, 600);
        centralwidget = new QWidget(MainWindow);
        centralwidget->setObjectName("centralwidget");
        O2Widget = new QWidget(centralwidget);
        O2Widget->setObjectName("O2Widget");
        O2Widget->setGeometry(QRect(10, 170, 41, 38));
        gridLayout = new QGridLayout(O2Widget);
        gridLayout->setObjectName("gridLayout");
        CO2Widget = new QWidget(centralwidget);
        CO2Widget->setObjectName("CO2Widget");
        CO2Widget->setGeometry(QRect(270, 170, 251, 191));
        label_2 = new QLabel(CO2Widget);
        label_2->setObjectName("label_2");
        label_2->setGeometry(QRect(20, 10, 51, 31));
        QFont font;
        font.setPointSize(20);
        label_2->setFont(font);
        doubleSpinBox_4 = new QDoubleSpinBox(CO2Widget);
        doubleSpinBox_4->setObjectName("doubleSpinBox_4");
        doubleSpinBox_4->setGeometry(QRect(180, 40, 62, 22));
        label_14 = new QLabel(CO2Widget);
        label_14->setObjectName("label_14");
        label_14->setGeometry(QRect(100, 30, 71, 41));
        label_14->setFont(font);
        doubleSpinBox_3 = new QDoubleSpinBox(CO2Widget);
        doubleSpinBox_3->setObjectName("doubleSpinBox_3");
        doubleSpinBox_3->setGeometry(QRect(180, 10, 62, 22));
        label_13 = new QLabel(CO2Widget);
        label_13->setObjectName("label_13");
        label_13->setGeometry(QRect(100, 0, 71, 41));
        label_13->setFont(font);
        CH4Widget = new QWidget(centralwidget);
        CH4Widget->setObjectName("CH4Widget");
        CH4Widget->setGeometry(QRect(530, 170, 261, 191));
        label_3 = new QLabel(CH4Widget);
        label_3->setObjectName("label_3");
        label_3->setGeometry(QRect(20, 10, 61, 21));
        QFont font1;
        font1.setPointSize(18);
        label_3->setFont(font1);
        doubleSpinBox_6 = new QDoubleSpinBox(CH4Widget);
        doubleSpinBox_6->setObjectName("doubleSpinBox_6");
        doubleSpinBox_6->setGeometry(QRect(200, 40, 62, 22));
        label_15 = new QLabel(CH4Widget);
        label_15->setObjectName("label_15");
        label_15->setGeometry(QRect(120, 0, 71, 41));
        label_15->setFont(font);
        label_16 = new QLabel(CH4Widget);
        label_16->setObjectName("label_16");
        label_16->setGeometry(QRect(120, 30, 71, 41));
        label_16->setFont(font);
        doubleSpinBox_5 = new QDoubleSpinBox(CH4Widget);
        doubleSpinBox_5->setObjectName("doubleSpinBox_5");
        doubleSpinBox_5->setGeometry(QRect(200, 10, 62, 22));
        H2Widget = new QWidget(centralwidget);
        H2Widget->setObjectName("H2Widget");
        H2Widget->setGeometry(QRect(10, 370, 251, 191));
        label_8 = new QLabel(H2Widget);
        label_8->setObjectName("label_8");
        label_8->setGeometry(QRect(10, 10, 81, 51));
        label_8->setFont(font);
        doubleSpinBox_8 = new QDoubleSpinBox(H2Widget);
        doubleSpinBox_8->setObjectName("doubleSpinBox_8");
        doubleSpinBox_8->setGeometry(QRect(170, 50, 62, 22));
        label_18 = new QLabel(H2Widget);
        label_18->setObjectName("label_18");
        label_18->setGeometry(QRect(90, 40, 71, 41));
        label_18->setFont(font);
        label_17 = new QLabel(H2Widget);
        label_17->setObjectName("label_17");
        label_17->setGeometry(QRect(90, 10, 71, 41));
        label_17->setFont(font);
        doubleSpinBox_7 = new QDoubleSpinBox(H2Widget);
        doubleSpinBox_7->setObjectName("doubleSpinBox_7");
        doubleSpinBox_7->setGeometry(QRect(170, 20, 62, 22));
        C2H4Widget = new QWidget(centralwidget);
        C2H4Widget->setObjectName("C2H4Widget");
        C2H4Widget->setGeometry(QRect(270, 370, 251, 191));
        label_10 = new QLabel(C2H4Widget);
        label_10->setObjectName("label_10");
        label_10->setGeometry(QRect(20, 10, 81, 51));
        label_10->setFont(font);
        doubleSpinBox_10 = new QDoubleSpinBox(C2H4Widget);
        doubleSpinBox_10->setObjectName("doubleSpinBox_10");
        doubleSpinBox_10->setGeometry(QRect(180, 50, 62, 22));
        doubleSpinBox_9 = new QDoubleSpinBox(C2H4Widget);
        doubleSpinBox_9->setObjectName("doubleSpinBox_9");
        doubleSpinBox_9->setGeometry(QRect(180, 20, 62, 22));
        label_19 = new QLabel(C2H4Widget);
        label_19->setObjectName("label_19");
        label_19->setGeometry(QRect(100, 10, 71, 41));
        label_19->setFont(font);
        label_20 = new QLabel(C2H4Widget);
        label_20->setObjectName("label_20");
        label_20->setGeometry(QRect(100, 40, 71, 41));
        label_20->setFont(font);
        CH4OWidget = new QWidget(centralwidget);
        CH4OWidget->setObjectName("CH4OWidget");
        CH4OWidget->setGeometry(QRect(530, 370, 261, 191));
        label_11 = new QLabel(CH4OWidget);
        label_11->setObjectName("label_11");
        label_11->setGeometry(QRect(20, 0, 81, 51));
        label_11->setFont(font);
        doubleSpinBox_12 = new QDoubleSpinBox(CH4OWidget);
        doubleSpinBox_12->setObjectName("doubleSpinBox_12");
        doubleSpinBox_12->setGeometry(QRect(200, 50, 62, 22));
        label_21 = new QLabel(CH4OWidget);
        label_21->setObjectName("label_21");
        label_21->setGeometry(QRect(120, 10, 71, 41));
        label_21->setFont(font);
        label_22 = new QLabel(CH4OWidget);
        label_22->setObjectName("label_22");
        label_22->setGeometry(QRect(120, 40, 71, 41));
        label_22->setFont(font);
        doubleSpinBox_11 = new QDoubleSpinBox(CH4OWidget);
        doubleSpinBox_11->setObjectName("doubleSpinBox_11");
        doubleSpinBox_11->setGeometry(QRect(200, 20, 62, 22));
        O2Widget_2 = new QWidget(centralwidget);
        O2Widget_2->setObjectName("O2Widget_2");
        O2Widget_2->setGeometry(QRect(10, 170, 251, 191));
        label_5 = new QLabel(O2Widget_2);
        label_5->setObjectName("label_5");
        label_5->setGeometry(QRect(20, 10, 51, 31));
        label_5->setFont(font);
        doubleSpinBox = new QDoubleSpinBox(O2Widget_2);
        doubleSpinBox->setObjectName("doubleSpinBox");
        doubleSpinBox->setGeometry(QRect(170, 10, 62, 22));
        label_7 = new QLabel(O2Widget_2);
        label_7->setObjectName("label_7");
        label_7->setGeometry(QRect(90, 0, 71, 41));
        label_7->setFont(font);
        label_12 = new QLabel(O2Widget_2);
        label_12->setObjectName("label_12");
        label_12->setGeometry(QRect(90, 30, 71, 41));
        label_12->setFont(font);
        doubleSpinBox_2 = new QDoubleSpinBox(O2Widget_2);
        doubleSpinBox_2->setObjectName("doubleSpinBox_2");
        doubleSpinBox_2->setGeometry(QRect(170, 40, 62, 22));
        widget = new QWidget(centralwidget);
        widget->setObjectName("widget");
        widget->setGeometry(QRect(10, 10, 781, 151));
        label = new QLabel(widget);
        label->setObjectName("label");
        label->setGeometry(QRect(40, 20, 161, 41));
        label->setFont(font);
        label_6 = new QLabel(widget);
        label_6->setObjectName("label_6");
        label_6->setGeometry(QRect(40, 80, 131, 41));
        label_6->setFont(font);
        MainWindow->setCentralWidget(centralwidget);
        menubar = new QMenuBar(MainWindow);
        menubar->setObjectName("menubar");
        menubar->setGeometry(QRect(0, 0, 800, 17));
        MainWindow->setMenuBar(menubar);
        statusbar = new QStatusBar(MainWindow);
        statusbar->setObjectName("statusbar");
        MainWindow->setStatusBar(statusbar);

        retranslateUi(MainWindow);

        QMetaObject::connectSlotsByName(MainWindow);
    } // setupUi

    void retranslateUi(QMainWindow *MainWindow)
    {
        MainWindow->setWindowTitle(QCoreApplication::translate("MainWindow", "MainWindow", nullptr));
        label_2->setText(QCoreApplication::translate("MainWindow", "CO2", nullptr));
        label_14->setText(QCoreApplication::translate("MainWindow", "Low", nullptr));
        label_13->setText(QCoreApplication::translate("MainWindow", "High", nullptr));
        label_3->setText(QCoreApplication::translate("MainWindow", "CH4", nullptr));
        label_15->setText(QCoreApplication::translate("MainWindow", "High", nullptr));
        label_16->setText(QCoreApplication::translate("MainWindow", "Low", nullptr));
        label_8->setText(QCoreApplication::translate("MainWindow", "H2", nullptr));
        label_18->setText(QCoreApplication::translate("MainWindow", "Low", nullptr));
        label_17->setText(QCoreApplication::translate("MainWindow", "High", nullptr));
        label_10->setText(QCoreApplication::translate("MainWindow", "C2H4", nullptr));
        label_19->setText(QCoreApplication::translate("MainWindow", "High", nullptr));
        label_20->setText(QCoreApplication::translate("MainWindow", "Low", nullptr));
        label_11->setText(QCoreApplication::translate("MainWindow", "CH4O", nullptr));
        label_21->setText(QCoreApplication::translate("MainWindow", "High", nullptr));
        label_22->setText(QCoreApplication::translate("MainWindow", "Low", nullptr));
        label_5->setText(QCoreApplication::translate("MainWindow", "O2", nullptr));
        label_7->setText(QCoreApplication::translate("MainWindow", "High", nullptr));
        label_12->setText(QCoreApplication::translate("MainWindow", "Low", nullptr));
        label->setText(QCoreApplication::translate("MainWindow", "Temperature", nullptr));
        label_6->setText(QCoreApplication::translate("MainWindow", "Humidity", nullptr));
    } // retranslateUi

};

namespace Ui {
    class MainWindow: public Ui_MainWindow {};
} // namespace Ui

QT_END_NAMESPACE

#endif // UI_MAINWINDOW_H
